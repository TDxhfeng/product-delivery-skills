"""验证图源可重复生成、安全文本和换行边界。"""

import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET


SCRIPT = Path(__file__).resolve().parents[1] / 'docs/scripts/render_architecture.py'


class DiagramTests(unittest.TestCase):
    """在临时目录渲染，不改工作区或访问网络。"""

    def test_skill_names_stay_whole_when_wrapped(self):
        """能容纳于一行的技能名不得拆成两个残词。"""
        spec = importlib.util.spec_from_file_location('diagram', SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        lines = module.wrap('x' * 65 + ' verification-before-completion')
        self.assertEqual(lines, ['x' * 65, 'verification-before-completion'])

    def test_render_is_deterministic_and_self_contained(self):
        """隔离生成结果可解析且不含脚本、HTML 或外部引用。"""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'scripts').mkdir()
            (root / 'assets').mkdir()
            shutil.copyfile(SCRIPT, root / 'scripts/render_architecture.py')
            command = [sys.executable, str(root / 'scripts/render_architecture.py')]
            subprocess.run(command, check=True, capture_output=True)
            first = (root / 'assets/architecture.svg').read_bytes()
            subprocess.run(command, check=True, capture_output=True)
            self.assertEqual(first, (root / 'assets/architecture.svg').read_bytes())
            svg = ET.fromstring(first)
            self.assertEqual(svg.tag, '{http://www.w3.org/2000/svg}svg')
            for element in svg.iter():
                self.assertNotIn(element.tag.split('}')[-1], ('script', 'foreignObject', 'image'))
                self.assertFalse(any(key.endswith('href') for key in element.attrib))
            self.assertNotIn(str(root).encode(), first)


if __name__ == '__main__':
    unittest.main()
