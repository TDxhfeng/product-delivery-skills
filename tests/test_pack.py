"""使用独立源码副本验证多入口安装，不修改真实技能目录。"""

from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/product-delivery/scripts/dependencies.py'


class PackTests(unittest.TestCase):
    """检查整包预检、文件复制、复用及失败退出。"""

    def setUp(self):
        """建立完整九入口的最小包，保留真实脚本和文件操作。"""
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.source = Path(self.tmp.name) / '源码 skills'
        self.dest = Path(self.tmp.name) / '宿主 skills'
        self.names = ['product-delivery', 'product-requirements', 'product-design', 'product-architecture',
                      'product-development', 'product-review', 'product-testing', 'product-release', 'product-operations']
        for name in self.names:
            folder = self.source / name
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: test entry\n---\n', encoding='utf-8')
            (folder / 'agents').mkdir()
            (folder / 'agents/openai.yaml').write_text(f'interface:\n  display_name: "{name}"\n', encoding='utf-8')
        self.manifest = self.source / 'product-delivery/entrypoints.json'
        self.manifest.write_text(json.dumps({'schema_version': 1, 'skills': self.names}), encoding='utf-8')
        self.script = self.source / 'product-delivery/scripts/dependencies.py'
        self.script.parent.mkdir()
        shutil.copyfile(SCRIPT, self.script)
        for relative in ('references/common.md', 'references/stages.md', 'references/usage-modes.md',
                         'references/dependencies.md', 'references/platforms.md', 'references/reviews.md',
                         'references/operations.md', 'references/aoci.md', 'registry.lock.json',
                         'integrations.lock.json', 'assets/progress.md'):
            path = self.source / 'product-delivery' / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('fixture shared resource\n', encoding='utf-8')

    def run_cli(self, command, *args, dest=None):
        """执行真实 CLI，收集退出状态和输出。"""
        return subprocess.run([sys.executable, str(self.script), command, '--dest', str(dest or self.dest), *args],
                              capture_output=True, text=True, encoding='utf-8',
                              env={**os.environ, 'PYTHONIOENCODING': 'utf-8'})

    def test_preview_has_no_writes(self):
        """预览必须列全独立入口而不创建目标目录。"""
        result = self.run_cli('install-pack')
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertFalse(self.dest.exists())
        for name in self.names:
            self.assertIn(name, result.stdout)

    def test_install_repeat_and_check(self):
        """完整复制各入口及 UI，重复安装不重写，随后检查通过。"""
        first = self.run_cli('install-pack', '--apply')
        self.assertEqual(first.returncode, 0, first.stderr + first.stdout)
        self.assertEqual({p.name for p in self.dest.iterdir()}, set(self.names))
        for source in self.source.rglob('*'):
            if source.is_file():
                self.assertEqual((self.dest / source.relative_to(self.source)).read_bytes(), source.read_bytes())
        before = {str(p): p.stat().st_mtime_ns for p in self.dest.rglob('*') if p.is_file()}
        self.assertEqual(self.run_cli('install-pack', '--apply').returncode, 0)
        self.assertEqual(before, {str(p): p.stat().st_mtime_ns for p in self.dest.rglob('*') if p.is_file()})
        self.assertEqual(self.run_cli('check-pack').returncode, 0)

    def test_conflict_prevents_partial_install(self):
        """任一入口冲突时不安装其他入口，旧内容原样保留。"""
        existing = self.dest / 'product-testing'
        existing.mkdir(parents=True)
        (existing / 'SKILL.md').write_text('user local edits', encoding='utf-8')
        result = self.run_cli('install-pack', '--apply')
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        self.assertEqual({p.name for p in self.dest.iterdir()}, {'product-testing'})
        self.assertEqual((existing / 'SKILL.md').read_text(), 'user local edits')

    def test_missing_source_prevents_partial_install(self):
        """源包缺少阶段入口时不先装一个看似完整的总入口。"""
        (self.source / 'product-testing/SKILL.md').unlink()
        result = self.run_cli('install-pack', '--apply')
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        self.assertFalse(self.dest.exists())

    def test_invalid_manifest_names_are_rejected(self):
        """拒绝路径逃逸、重复名称、缺少核心和无效清单结构。"""
        for manifest in ({'schema_version': 1, 'skills': ['product-delivery', '../escape']},
                         {'schema_version': 1, 'skills': ['product-delivery', 'product-delivery']},
                         {'schema_version': 1, 'skills': ['product-review']},
                         {'schema_version': 1, 'skills': 'product-delivery'},
                         {'schema_version': 9, 'skills': self.names}):
            with self.subTest(manifest=manifest):
                self.manifest.write_text(json.dumps(manifest), encoding='utf-8')
                result = self.run_cli('install-pack', '--apply')
                self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
                self.assertFalse(self.dest.exists())

    def test_declared_name_mismatch_is_rejected(self):
        """目录名与可发现技能名不一致时不能交付错名入口。"""
        (self.source / 'product-review/SKILL.md').write_text('---\nname: wrong\ndescription: test\n---\n', encoding='utf-8')
        result = self.run_cli('install-pack', '--apply')
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        self.assertFalse(self.dest.exists())

    def test_source_nested_destination_rejected(self):
        """禁止把包安装进源码树造成递归复制。"""
        target = self.source / 'nested'
        result = self.run_cli('install-pack', '--apply', dest=target)
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        self.assertFalse(target.exists())

    def test_check_reports_missing_and_modified(self):
        """检查缺项或修改后返回失败，不把目录存在当成成功。"""
        missing = self.run_cli('check-pack')
        self.assertEqual(missing.returncode, 1, missing.stderr + missing.stdout)
        self.assertFalse(self.dest.exists())
        installed = self.run_cli('install-pack', '--apply')
        self.assertEqual(installed.returncode, 0, installed.stderr + installed.stdout)
        (self.dest / 'product-review/extra.txt').write_text('local change', encoding='utf-8')
        changed = self.run_cli('check-pack')
        self.assertEqual(changed.returncode, 1, changed.stderr + changed.stdout)
        self.assertIn('product-review: conflict', changed.stdout)

    def test_incomplete_manifest_is_not_a_valid_pack(self):
        """不能把删掉或替换入口的清单当作完整九入口交付。"""
        for names in (['product-delivery'], self.names[:-1], self.names[:-1] + ['replacement']):
            self.manifest.write_text(json.dumps({'schema_version': 1, 'skills': names}), encoding='utf-8')
            for command in ('install-pack', 'check-pack'):
                with self.subTest(names=names, command=command):
                    result = self.run_cli(command, '--apply')
                    self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                    self.assertFalse(self.dest.exists())

    def test_missing_or_empty_shared_resources_and_ui_block_install(self):
        """共享规则或 UI 缺失/为空时，安装与检查都不能报告整包就绪。"""
        for relative in ('product-delivery/references/common.md', 'product-delivery/references/aoci.md',
                         'product-delivery/references/stages.md', 'product-review/agents/openai.yaml'):
            path = self.source / relative
            original = path.read_bytes()
            for empty in (False, True):
                with self.subTest(relative=relative, empty=empty):
                    if empty:
                        path.write_bytes(b'')
                    else:
                        path.unlink()
                    for command in ('install-pack', 'check-pack'):
                        result = self.run_cli(command, '--apply')
                        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                        self.assertFalse(self.dest.exists())
                    path.write_bytes(original)

    def test_explicit_selectors_cannot_silently_install_all_entries(self):
        """显式传入默认筛选值也应拒绝，避免想装单阶段却写入整包。"""
        for args in (('--stage', 'requirements'), ('--platform', 'common'), ('--skill', 'product-review')):
            with self.subTest(args=args):
                result = self.run_cli('install-pack', '--apply', *args)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertFalse(self.dest.exists())


if __name__ == '__main__':
    unittest.main()
