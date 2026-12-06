"""按锁定来源安装 Skill；默认只预览，不安装 SDK 或 MCP。"""

import argparse
from functools import lru_cache
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import tempfile
from urllib.request import Request, urlopen
import zipfile


ROOT = Path(__file__).resolve().parents[1]
STAGES = ('requirements', 'design', 'architecture', 'develop', 'review', 'test', 'release', 'iterate')
STAGE_ALIASES = {'ops': 'release', 'operate': 'iterate'}
MAX_ARCHIVE = 128 * 1024 * 1024
MAX_SKILL = 32 * 1024 * 1024
RECEIPT = '.product-delivery-receipt.json'


def safe_relative(value):
    """拒绝跨平台路径逃逸及 Windows 特殊文件名。"""
    path = PurePosixPath(value)
    reserved = {'CON', 'PRN', 'AUX', 'NUL'} | {f'{p}{n}' for p in ('COM', 'LPT') for n in range(1, 10)}
    if not value or '\\' in value or path.is_absolute() or '..' in path.parts:
        raise ValueError('Unsafe relative path')
    for part in path.parts:
        if ':' in part or part.endswith((' ', '.')) or part.split('.')[0].upper() in reserved:
            raise ValueError('Unsupported path component')
    return path


def validate_source(source):
    """只接受 GitHub 仓库、完整提交号和 SHA256 锁。"""
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', source['repo']):
        raise ValueError('Invalid repository')
    if not re.fullmatch(r'[0-9a-f]{40}', source['commit']):
        raise ValueError('Commit must be pinned')
    if not re.fullmatch(r'[0-9a-f]{64}', source['archive_sha256']):
        raise ValueError('Archive must have SHA256')


@lru_cache(maxsize=2)
def download(url):
    """从固定 HTTPS 来源下载有大小限制的归档，不读取凭证。"""
    request = Request(url, headers={'User-Agent': 'product-delivery-skills/0.1'})
    with urlopen(request, timeout=60) as response:
        data = response.read(MAX_ARCHIVE + 1)
    if len(data) > MAX_ARCHIVE:
        raise ValueError('Archive exceeds size limit')
    return data


def file_hashes(directory):
    """计算完整目录哈希并拒绝链接；忽略解释器生成的缓存。"""
    result = {}
    for path in sorted(directory.rglob('*')):
        linked = path.is_symlink() or (os.name == 'nt' and path.lstat().st_file_attributes & 0x400)
        if linked:
            raise ValueError('Linked paths are not supported')
        relative = path.relative_to(directory)
        if '__pycache__' in relative.parts or path.suffix == '.pyc' or relative.as_posix() == RECEIPT:
            continue
        if path.is_file():
            result[path.relative_to(directory).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def target_path(dest, name):
    """限制技能名并保证目标是指定根目录的直接子目录。"""
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError('Invalid skill name')
    root = dest.expanduser().resolve()
    target = root / name
    if target.is_symlink() or target.resolve().parent != root:
        raise ValueError('Linked target is not supported')
    if os.name == 'nt' and target.exists() and target.lstat().st_file_attributes & 0x400:
        raise ValueError('Reparse target is not supported')
    return root, target


def status(entry, source, dest):
    """比较来源收据和文件内容，不以目录存在冒充已验证。"""
    root, target = target_path(dest, entry['name'])
    if not target.exists():
        return 'missing'
    receipt = target / RECEIPT
    if receipt.is_symlink() or (os.name == 'nt' and receipt.exists() and receipt.lstat().st_file_attributes & 0x400):
        return 'conflict'
    if not receipt.is_file():
        return 'existing-unverified'
    try:
        record = json.loads(receipt.read_text(encoding='utf-8'))
        if not isinstance(record, dict) or not isinstance(record.get('source'), dict) or not isinstance(record.get('files'), dict):
            return 'conflict'
        identity = {'repo': source['repo'], 'commit': source['commit'], 'path': entry['path'],
                    'archive_sha256': source['archive_sha256']}
        if record['source'] == identity and record['files'] == file_hashes(target):
            return 'verified'
    except (OSError, ValueError, KeyError):
        pass
    return 'conflict'


def unpack_skill(data, entry, destination):
    """仅写出目标技能和许可证，拒绝恶意 ZIP 成员。"""
    prefix = safe_relative(entry['path'])
    license_path = safe_relative(entry['license_path'])
    seen = set()
    selected = []
    roots = set()
    with zipfile.ZipFile(io.BytesIO(data)) as bundle:
        for item in bundle.infolist():
            relative = safe_relative(item.filename.rstrip('/'))
            key = str(relative).casefold()
            if key in seen:
                raise ValueError('Archive path collision')
            seen.add(key)
            roots.add(relative.parts[0])
            if item.is_dir() or len(relative.parts) < 2:
                continue
            inner = PurePosixPath(*relative.parts[1:])
            belongs = prefix == PurePosixPath('.') or inner.is_relative_to(prefix)
            if (inner == license_path or belongs) and stat.S_ISLNK(item.external_attr >> 16):
                raise ValueError('Selected archive symlink rejected')
            if inner == license_path:
                selected.append((item, PurePosixPath('_upstream-license.txt')))
            if belongs:
                output = inner if prefix == PurePosixPath('.') else inner.relative_to(prefix)
                selected.append((item, output))
        if len(roots) != 1:
            raise ValueError('Archive must have one root')
        if sum(item.file_size for item, _ in selected) > MAX_SKILL:
            raise ValueError('Skill exceeds size limit')
        outputs = [str(path).casefold() for _, path in selected]
        if RECEIPT in outputs:
            raise ValueError('Reserved receipt name in archive')
        if len(outputs) != len(set(outputs)):
            raise ValueError('Output collision')
        if 'skill.md' not in outputs or '_upstream-license.txt' not in outputs:
            raise ValueError('Missing SKILL.md or license')
        for item, relative in selected:
            target = destination.joinpath(*relative.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(bundle.read(item))
    text = (destination / 'SKILL.md').read_text(encoding='utf-8')
    frontmatter = text.split('---', 2)
    if len(frontmatter) != 3 or frontmatter[0].strip():
        raise ValueError('Invalid SKILL.md frontmatter')
    name = re.search(r'^name:\s*([^\r\n]+)', frontmatter[1], re.MULTILINE)
    if not name or name.group(1).strip().strip('\"\'') != entry['name']:
        raise ValueError('Declared skill name differs from registry')


def install_entry(entry, source, dest):
    """验证归档后暂存并重命名；已有目标一律不覆盖。"""
    validate_source(source)
    current = status(entry, source, dest)
    if current == 'verified':
        return current
    if current != 'missing':
        raise ValueError(entry['name'] + ': ' + current + '; existing files preserved')
    data = download(f"https://codeload.github.com/{source['repo']}/zip/{source['commit']}")
    if hashlib.sha256(data).hexdigest() != source['archive_sha256']:
        raise ValueError('Archive SHA256 mismatch')
    root, target = target_path(dest, entry['name'])
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.product-delivery-', dir=root) as temp:
        staged = Path(temp) / entry['name']
        staged.mkdir()
        unpack_skill(data, entry, staged)
        record = {'source': {'repo': source['repo'], 'commit': source['commit'], 'path': entry['path'],
                             'archive_sha256': source['archive_sha256']}, 'files': file_hashes(staged)}
        pending = Path(temp) / 'receipt.json'
        pending.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        if target.exists():
            raise ValueError('Target appeared during install; preserved')
        pending.replace(staged / RECEIPT)
        staged.rename(target)
    return 'installed'


def install_self(source, dest):
    """复制自身到宿主技能目录，不覆盖不同版本。"""
    root, target = target_path(dest, 'product-delivery')
    source = source.resolve()
    if root == source or root.is_relative_to(source):
        raise ValueError('Destination cannot be inside source skill')
    expected = file_hashes(source)
    if not (source / 'SKILL.md').is_file():
        raise ValueError('Missing local skill entrypoint')
    if target.exists():
        if file_hashes(target) == expected:
            return 'verified'
        raise ValueError('product-delivery already exists with different content; preserved')
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.product-delivery-', dir=root) as temp:
        staged = Path(temp) / 'product-delivery'
        shutil.copytree(source, staged, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        if file_hashes(staged) != expected:
            raise ValueError('Local copy verification failed')
        if target.exists():
            raise ValueError('Target appeared during install; preserved')
        staged.rename(target)
    return 'installed'


def target_tags(platform):
    """解析开放的依赖标签；标签不是产品形态支持白名单。"""
    tags = {value.strip().lower() for value in platform.split(',')}
    if any(not re.fullmatch(r'[a-z][a-z0-9-]*', value) for value in tags):
        raise ValueError('Use comma-separated target tags, for example web,desktop')
    return tags


def select_entries(registry, stage, platform, names):
    """按阶段和平台选依赖，所有选择都包含文档规则。"""
    stage = STAGE_ALIASES.get(stage, stage)
    if stage not in ('all',) + STAGES:
        raise ValueError('Unknown stage: ' + stage)
    tags = target_tags(platform)
    entries = registry['skills']
    available = {e['name'] for e in entries}
    if set(names) - available:
        raise ValueError('Unknown skill: ' + ', '.join(sorted(set(names) - available)))
    selected = []
    for entry in entries:
        required = entry['name'] == 'humanizer-zh'
        matches = ((stage == 'all' or stage in entry['stages'] or 'all' in entry['stages'])
                   and ('all' in tags or tags.intersection(entry['platforms']) or 'all' in entry['platforms']))
        matches = matches and (not entry.get('optional', False) or stage == 'all')
        if required or (entry['name'] in names if names else matches):
            selected.append(entry)
    return selected


def main(argv=None):
    """提供只读检查、预览和显式安装命令。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('check', 'install', 'install-self'))
    parser.add_argument('--dest', type=Path, required=True, help='Explicit host skills directory')
    parser.add_argument('--stage', choices=('all',) + STAGES + tuple(STAGE_ALIASES), default='requirements')
    parser.add_argument('--platform', default='common', help='Target tags, e.g. web,desktop; default common; all selects every target')
    parser.add_argument('--skill', action='append', default=[])
    parser.add_argument('--apply', action='store_true', help='Perform installation; otherwise preview only')
    args = parser.parse_args(argv)
    try:
        if args.command == 'install-self':
            print(install_self(ROOT, args.dest) if args.apply else 'preview: install product-delivery; no writes')
            return 0
        registry = json.loads((ROOT / 'registry.lock.json').read_text(encoding='utf-8'))
        entries = select_entries(registry, args.stage, args.platform, args.skill)
        known = {tag for entry in registry['skills'] for tag in entry['platforms']}
        unmatched = target_tags(args.platform) - known - {'common', 'all'}
        if unmatched:
            print('NOTE: no registered platform-specific skills: ' + ', '.join(sorted(unmatched))
                  + '; using common or explicitly selected skills, not a support certification')
        failures = 0
        for entry in entries:
            source = registry['sources'][entry['source']]
            try:
                result = (install_entry(entry, source, args.dest)
                          if args.command == 'install' and args.apply else status(entry, source, args.dest))
                print(entry['name'] + ': ' + result)
                if args.command == 'check' and result != 'verified':
                    failures += 1
            except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
                print(entry['name'] + ': ERROR ' + str(exc))
                failures += 1
        return 1 if failures else 0
    except (OSError, ValueError, KeyError) as exc:
        print('ERROR: ' + str(exc))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
