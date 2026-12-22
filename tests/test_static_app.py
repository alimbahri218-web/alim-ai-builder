import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class StaticAppTest(unittest.TestCase):
    def test_required_controls_are_present(self) -> None:
        control_ids = [
            "builder-form",
            "site-name",
            "site-type",
            "site-description",
            "accent-color",
            "code-output",
            "preview-frame",
            "copy-button",
            "download-button",
        ]
        for control_id in control_ids:
            with self.subTest(control_id=control_id):
                self.assertIn(f'id="{control_id}"', HTML)
        self.assertIn("const scriptClose = '<' + '/script>';", HTML)

    def test_no_external_assets(self) -> None:
        for pattern in ['src="http', "src='http", 'href="http', "href='http"]:
            with self.subTest(pattern=pattern):
                self.assertNotIn(pattern, HTML)

    @unittest.skipUnless(shutil.which("node"), "Node.js is required")
    def test_generated_website(self) -> None:
        result = subprocess.run(
            ["node", str(ROOT / "tests" / "static_app_harness.cjs")],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
