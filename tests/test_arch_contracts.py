import unittest

from src.config import DEFAULT_OUTPUT_ROOT, SAMPLE_SCRIPT
from src.web_studio import render_studio_home_html
from ultra_modules import hub


class ArchContractTests(unittest.TestCase):
    def test_web_studio_renders_html_with_sample_script(self):
        html = render_studio_home_html()
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn(SAMPLE_SCRIPT[:20], html)
        self.assertTrue(DEFAULT_OUTPUT_ROOT)

    def test_ultra_hub_lists_modules(self):
        mods = hub.list_modules()
        self.assertGreaterEqual(len(mods), 130)
        res = hub.invoke("__nonexistent_module__")
        self.assertFalse(res["ok"])
        self.assertIn("模块加载失败", res["error"])


if __name__ == "__main__":
    unittest.main()
