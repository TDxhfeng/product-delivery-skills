"""验证安装行为，不运行第三方脚本或连接真实账号。"""

import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import subprocess
import sys


MODULE = Path(__file__).resolve().parents[1] / 'skills/product-delivery/scripts/dependencies.py'


def archive(files):
    """构造可控的上游 ZIP，不依赖网络。"""
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w') as bundle:
        for name, content in files.items():
            bundle.writestr(name, content)
    return output.getvalue()


class InstallationTests(unittest.TestCase):
    """以真实文件操作覆盖安装、复用和拒绝行为。"""

    @classmethod
    def setUpClass(cls):
        """加载待测脚本，初次运行以缺失实现失败。"""
        spec = importlib.util.spec_from_file_location('dependencies', MODULE)
        cls.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.module)

    def setUp(self):
        """为每项测试建立隔离的中文路径。"""
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dest = Path(self.tmp.name) / '中文 skills'
        self.data = archive({'repo/skills/demo/SKILL.md': '---\nname: demo\ndescription: example\n---\n正文\n',
                             'repo/skills/demo/scripts/check.py': 'print("not executed")\n',
                             'repo/LICENSE': 'Example license\n'})
        self.source = {'repo': 'example/repo', 'commit': 'a' * 40,
                       'archive_sha256': hashlib.sha256(self.data).hexdigest()}
        self.entry = {'name': 'demo', 'source': 'example', 'path': 'skills/demo', 'license_path': 'LICENSE'}

    def install(self, data=None):
        """仅替换网络边界，保留真实验证与写盘。"""
        with patch.object(self.module, 'download', return_value=self.data if data is None else data):
            return self.module.install_entry(self.entry, self.source, self.dest)

    def test_optional_skills_require_name_or_all_stages(self):
        """阶段默认不选专项能力，显式名称或全阶段选择才包含。"""
        registry = {'skills': [
            {'name': 'humanizer-zh', 'stages': ['all'], 'platforms': ['all']},
            {'name': 'specialist', 'stages': ['iterate'], 'platforms': ['all'], 'optional': True}]}
        names = lambda entries: {entry['name'] for entry in entries}
        self.assertEqual(names(self.module.select_entries(registry, 'iterate', 'all', [])), {'humanizer-zh'})
        self.assertIn('specialist', names(self.module.select_entries(registry, 'iterate', 'common', ['specialist'])))
        self.assertIn('specialist', names(self.module.select_entries(registry, 'all', 'common', [])))

    def test_complete_skill_larger_than_32_mib_is_preserved(self):
        """完整保留含资源的大技能，不能为通过旧上限而裁剪内容。"""
        payload = b'x' * (40 * 1024 * 1024)
        data = archive({'repo/SKILL.md': '---\nname: demo\n---\n',
                        'repo/assets/media.bin': payload, 'repo/LICENSE': 'MIT\n'})
        entry = dict(self.entry, path='.')
        self.module.unpack_skill(data, entry, self.dest)
        self.assertEqual((self.dest / 'assets/media.bin').read_bytes(), payload)
        self.assertEqual((self.dest / '_upstream-license.txt').read_text(), 'MIT\n')

    def test_skill_over_64_mib_is_rejected_before_writes(self):
        """提高兼容容量后仍拒绝超限包，且不留下部分文件。"""
        data = archive({'repo/SKILL.md': '---\nname: demo\n---\n',
                        'repo/assets/media.bin': b'x' * (64 * 1024 * 1024), 'repo/LICENSE': 'MIT\n'})
        with self.assertRaisesRegex(ValueError, 'Skill exceeds size limit'):
            self.module.unpack_skill(data, dict(self.entry, path='.'), self.dest)
        self.assertFalse(self.dest.exists())

    def test_design_selects_default_interactive_prototype_skill(self):
        """所有形态的设计安装包含默认原型技能，其他阶段不无故加载。"""
        registry = json.loads((MODULE.parents[1] / 'registry.lock.json').read_text(encoding='utf-8'))
        for platform in ('common', 'web', 'ios', 'android', 'harmonyos', 'desktop'):
            with self.subTest(platform=platform):
                selected = self.module.select_entries(registry, 'design', platform, [])
                self.assertIn('huashu-design', {entry['name'] for entry in selected})
        requirements = self.module.select_entries(registry, 'requirements', 'common', [])
        self.assertNotIn('huashu-design', {entry['name'] for entry in requirements})

    def test_stage_baselines_and_object_review_selection(self):
        """设计和架构具备基础审查能力，按对象选评审不受阶段过滤。"""
        registry = json.loads((MODULE.parents[1] / 'registry.lock.json').read_text(encoding='utf-8'))
        design = {e['name'] for e in self.module.select_entries(registry, 'design', 'common', [])}
        architecture = {e['name'] for e in self.module.select_entries(registry, 'architecture', 'common', [])}
        self.assertIn('product-manager-toolkit', design)
        self.assertIn('senior-devops', architecture)
        for specialists in (['product-manager-toolkit', 'product-discovery'],
                            ['ux-researcher-designer', 'product-manager-toolkit'],
                            ['senior-architect', 'senior-security', 'senior-devops']):
            selected = {e['name'] for e in self.module.select_entries(registry, 'review', 'common', specialists)}
            self.assertEqual(selected, set(specialists) | {'humanizer-zh'})

    def test_first_install_preserves_bytes_and_license(self):
        """漏写文件或许可证时应失败。"""
        self.assertEqual(self.install(), 'installed')
        self.assertIn('正文', (self.dest / 'demo/SKILL.md').read_text(encoding='utf-8'))
        self.assertEqual((self.dest / 'demo/_upstream-license.txt').read_text(), 'Example license\n')
        self.assertEqual(self.module.status(self.entry, self.source, self.dest), 'verified')

    def test_repeat_install_never_downloads(self):
        """重复安装不访问网络，也不重写已有内容。"""
        self.install()
        before = (self.dest / 'demo/SKILL.md').stat().st_mtime_ns
        with patch.object(self.module, 'download', side_effect=AssertionError('unexpected network')):
            self.assertEqual(self.module.install_entry(self.entry, self.source, self.dest), 'verified')
        self.assertEqual((self.dest / 'demo/SKILL.md').stat().st_mtime_ns, before)

    def test_unmanaged_existing_is_not_overwritten(self):
        """同名手工安装内容必须原样保留。"""
        existing = self.dest / 'demo'
        existing.mkdir(parents=True)
        (existing / 'SKILL.md').write_text('user version', encoding='utf-8')
        with self.assertRaises(ValueError):
            self.install()
        self.assertEqual((existing / 'SKILL.md').read_text(), 'user version')

    def test_modified_and_extra_files_are_detected(self):
        """收据不能掩盖本地修改或新增文件。"""
        self.install()
        (self.dest / 'demo/extra.txt').write_text('extra')
        self.assertEqual(self.module.status(self.entry, self.source, self.dest), 'conflict')
        with self.assertRaises(ValueError):
            self.install()

    def test_changed_locked_version_is_conflict(self):
        """不能静默将旧版本当作锁定版本。"""
        self.install()
        self.source['commit'] = 'b' * 40
        self.assertEqual(self.module.status(self.entry, self.source, self.dest), 'conflict')

    def test_hash_failure_leaves_no_skill(self):
        """下载校验失败不得留下可加载目录。"""
        with self.assertRaises(ValueError):
            self.install(self.data + b'changed')
        self.assertFalse((self.dest / 'demo').exists())

    def test_network_failure_leaves_no_skill(self):
        """网络失败不得冒充安装成功。"""
        with patch.object(self.module, 'download', side_effect=OSError('offline')):
            with self.assertRaises(OSError):
                self.module.install_entry(self.entry, self.source, self.dest)
        self.assertFalse((self.dest / 'demo').exists())

    def test_missing_skill_rejected(self):
        """不存在入口的上游目录不能被安装。"""
        data = archive({'repo/skills/demo/README.md': 'not a skill', 'repo/LICENSE': 'license'})
        self.source['archive_sha256'] = hashlib.sha256(data).hexdigest()
        with self.assertRaises(ValueError):
            self.install(data)
        self.assertFalse((self.dest / 'demo').exists())

    def test_archive_traversal_rejected(self):
        """ZIP 相对路径逃逸不能写到目标以外。"""
        data = archive({'repo/skills/demo/SKILL.md': 'x', 'repo/../escaped': 'bad'})
        self.source['archive_sha256'] = hashlib.sha256(data).hexdigest()
        with self.assertRaises(ValueError):
            self.install(data)
        self.assertFalse((Path(self.tmp.name) / 'escaped').exists())

    def test_archive_symlink_rejected(self):
        """拒绝上游符号链接。"""
        output = io.BytesIO()
        with zipfile.ZipFile(output, 'w') as bundle:
            item = zipfile.ZipInfo('repo/skills/demo/SKILL.md')
            item.create_system = 3
            item.external_attr = 0o120777 << 16
            bundle.writestr(item, '../../outside')
        data = output.getvalue()
        self.source['archive_sha256'] = hashlib.sha256(data).hexdigest()
        with self.assertRaises(ValueError):
            self.install(data)

    def test_windows_case_collision_rejected(self):
        """拒绝在 Windows 上覆盖彼此的归档成员。"""
        data = archive({'repo/skills/demo/SKILL.md': 'x', 'repo/skills/demo/skill.md': 'y'})
        self.source['archive_sha256'] = hashlib.sha256(data).hexdigest()
        with self.assertRaises(ValueError):
            self.install(data)

    def test_destination_failure_leaves_no_receipt(self):
        """安装目的地不可写时不得记录成功。"""
        self.dest.parent.joinpath(self.dest.name).write_text('not a folder')
        with self.assertRaises(OSError):
            self.install()

    def test_selection_always_includes_document_dependency(self):
        """任一阶段都应包含文档依赖，且排除其他平台。"""
        registry = {'skills': [
            {'name': 'humanizer-zh', 'stages': ['all'], 'platforms': ['all']},
            {'name': 'web', 'stages': ['develop'], 'platforms': ['web']},
            {'name': 'mobile', 'stages': ['develop'], 'platforms': ['android']},
        ]}
        selected = self.module.select_entries(registry, 'develop', 'web', [])
        self.assertEqual([e['name'] for e in selected], ['humanizer-zh', 'web'])

    def test_explicit_unknown_skill_rejected(self):
        """拼错名称不能静默安装另一组技能。"""
        with self.assertRaises(ValueError):
            self.module.select_entries({'skills': []}, 'develop', 'web', ['typo'])

    def test_self_install_and_conflict(self):
        """安装自身时保留文件，并拒绝覆盖不同的已安装版本。"""
        source = Path(self.tmp.name) / 'source'
        source.mkdir()
        (source / 'SKILL.md').write_text('---\nname: product-delivery\n---\n', encoding='utf-8')
        self.assertEqual(self.module.install_self(source, self.dest), 'installed')
        self.assertEqual(self.module.install_self(source, self.dest), 'verified')
        (source / 'SKILL.md').write_text('new version', encoding='utf-8')
        with self.assertRaises(ValueError):
            self.module.install_self(source, self.dest)

    def test_wrong_declared_name_is_rejected(self):
        """注册表名称不能与实际技能名不一致。"""
        data = archive({'repo/skills/demo/SKILL.md': '---\nname: different\n---\n',
                        'repo/LICENSE': 'Example license'})
        self.source['archive_sha256'] = hashlib.sha256(data).hexdigest()
        with self.assertRaises(ValueError):
            self.install(data)
        self.assertFalse((self.dest / 'demo').exists())

    def test_preview_never_creates_destination(self):
        """命令行默认预览不能写目录或执行安装。"""
        result = subprocess.run([sys.executable, str(MODULE), 'install', '--skill', 'humanizer-zh',
                                 '--dest', str(self.dest)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('missing', result.stdout)
        self.assertFalse(self.dest.exists())

    def test_check_missing_returns_failure(self):
        """检查缺项应返回非零状态，供调用方识别阻塞。"""
        result = subprocess.run([sys.executable, str(MODULE), 'check', '--skill', 'humanizer-zh',
                                 '--dest', str(self.dest)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertFalse(self.dest.exists())

    def test_receipt_failure_does_not_leave_loadable_skill(self):
        """收据提交失败时不留下看似完成的技能。"""
        original = Path.replace

        def fail_receipt(path, target):
            """仅模拟外部文件系统的收据写入故障。"""
            if path.name == 'receipt.json':
                raise PermissionError('receipt denied')
            return original(path, target)

        with patch.object(Path, 'replace', fail_receipt):
            with self.assertRaises(PermissionError):
                self.install()
        self.assertFalse((self.dest / 'demo').exists())

    def test_unselected_archive_link_is_not_extracted(self):
        """无关技能的链接不阻断安装，也不得被解包。"""
        output = io.BytesIO(self.data)
        with zipfile.ZipFile(output, 'a') as bundle:
            item = zipfile.ZipInfo('repo/other/link')
            item.create_system = 3
            item.external_attr = 0o120777 << 16
            bundle.writestr(item, '../../outside')
        data = output.getvalue()
        self.source['archive_sha256'] = hashlib.sha256(data).hexdigest()
        self.assertEqual(self.install(data), 'installed')
        self.assertFalse((self.dest / 'other').exists())

    def test_receipt_is_committed_with_skill_and_bad_shape_is_conflict(self):
        """技能收据一起提交，错误 JSON 结构只能报告冲突。"""
        self.install()
        receipt = self.dest / 'demo/.product-delivery-receipt.json'
        self.assertTrue(receipt.is_file())
        for value in (None, [], {'source': []}, {'files': []}):
            receipt.write_text(json.dumps(value), encoding='utf-8')
            self.assertEqual(self.module.status(self.entry, self.source, self.dest), 'conflict')

    def test_receipt_symlink_is_not_trusted(self):
        """检查阶段也拒绝链接收据，不读外部元数据。"""
        self.install()
        receipt = self.dest / 'demo/.product-delivery-receipt.json'
        self.assertTrue(receipt.exists())
        outside = Path(self.tmp.name) / 'outside.json'
        outside.write_bytes(receipt.read_bytes())
        receipt.unlink()
        try:
            os.symlink(outside, receipt)
        except OSError:
            self.skipTest('Symlink creation unavailable on this host')
        self.assertEqual(self.module.status(self.entry, self.source, self.dest), 'conflict')

    def test_directory_commit_failure_leaves_no_installed_receipt(self):
        """最后目录提交失败时文件和收据均不能残留为已安装。"""
        with patch.object(Path, 'rename', side_effect=PermissionError('rename denied')):
            with self.assertRaises(PermissionError):
                self.install()
        self.assertFalse((self.dest / 'demo').exists())
        self.assertFalse((self.dest / '.product-delivery-receipts/demo.json').exists())

    def test_cache_named_parent_does_not_hide_modified_files(self):
        """父目录名字不能使完整性检查忽略所有文件。"""
        self.dest = Path(self.tmp.name) / '__pycache__' / 'skills'
        self.install()
        (self.dest / 'demo/SKILL.md').write_text('modified', encoding='utf-8')
        self.assertEqual(self.module.status(self.entry, self.source, self.dest), 'conflict')

    def test_self_install_rejects_nested_destination_before_copy(self):
        """在复制前拒绝会产生自复制的源内目标。"""
        source = Path(self.tmp.name) / 'source'
        source.mkdir()
        (source / 'SKILL.md').write_text('skill', encoding='utf-8')
        with patch.object(self.module.shutil, 'copytree', side_effect=AssertionError('recursive copy')):
            with self.assertRaises(ValueError):
                self.module.install_self(source, source / 'nested')
        self.assertFalse((source / 'nested').exists())

    def test_multiple_targets_select_union_without_duplicates(self):
        """同一产品的多个目标应取并集，不带入无关端。"""
        registry = {'skills': [
            {'name': 'humanizer-zh', 'stages': ['all'], 'platforms': ['all']},
            {'name': 'shared', 'stages': ['design'], 'platforms': ['all']},
            {'name': 'web-design', 'stages': ['design'], 'platforms': ['web']},
            {'name': 'ios-design', 'stages': ['design'], 'platforms': ['ios']},
            {'name': 'android-design', 'stages': ['design'], 'platforms': ['android']},
        ]}
        selected = self.module.select_entries(registry, 'design', 'web, ios,web', [])
        self.assertEqual([entry['name'] for entry in selected], ['humanizer-zh', 'shared', 'web-design', 'ios-design'])

    def test_new_target_cli_uses_common_skills_without_installing(self):
        """未预设形态不应被 CLI 拒绝，也不能冒充具备专属技能。"""
        result = subprocess.run([sys.executable, str(MODULE), 'install', '--stage', 'design',
                                 '--platform', 'desktop', '--dest', str(self.dest)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('ux-researcher-designer: missing', result.stdout)
        self.assertIn('no registered platform-specific skills: desktop', result.stdout)
        self.assertNotIn('frontend-design:', result.stdout)
        self.assertFalse(self.dest.exists())

    def test_default_cli_does_not_select_all_platforms(self):
        """未决定形态时只列通用依赖，不把各端候选全部选上。"""
        result = subprocess.run([sys.executable, str(MODULE), 'install', '--stage', 'design',
                                 '--dest', str(self.dest)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('ux-researcher-designer: missing', result.stdout)
        self.assertNotIn('frontend-design:', result.stdout)
        self.assertNotIn('apple-hig-expert:', result.stdout)

    def test_operations_aliases_select_required_registered_capabilities(self):
        """运营与运维入口应分别找到产品分析和运行维护能力。"""
        registry = json.loads((MODULE.parents[1] / 'registry.lock.json').read_text(encoding='utf-8'))
        ops = {e['name'] for e in self.module.select_entries(registry, 'ops', 'common', [])}
        operate = {e['name'] for e in self.module.select_entries(registry, 'operate', 'common', [])}
        self.assertTrue({'humanizer-zh', 'senior-devops', 'systematic-debugging',
                         'verification-before-completion'} <= ops)
        self.assertTrue({'humanizer-zh', 'product-analytics', 'product-manager-toolkit', 'product-strategist'} <= operate)

    def test_operations_alias_cli_is_available(self):
        """命令行别名应与直接选择内部阶段一样可以预览。"""
        for alias, expected in [('ops', 'senior-devops'), ('operate', 'product-analytics')]:
            with self.subTest(alias=alias):
                result = subprocess.run([sys.executable, str(MODULE), 'install', '--stage', alias,
                                         '--dest', str(self.dest)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(expected + ': missing', result.stdout)
                self.assertFalse(self.dest.exists())

    def test_invalid_target_selector_rejected_without_writes(self):
        """开放标签不等于接受空值、路径或拼错的阶段。"""
        registry = {'skills': []}
        for target in ('', 'web,', '../outside', 'web;cmd'):
            with self.subTest(target=target), self.assertRaises(ValueError):
                self.module.select_entries(registry, 'design', target, [])
        with self.assertRaises(ValueError):
            self.module.select_entries(registry, 'typo', 'common', [])


if __name__ == '__main__':
    unittest.main()
