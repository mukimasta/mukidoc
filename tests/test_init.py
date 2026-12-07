"""Tests for the initialization script: python3 -m unittest discover tests"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "mukidoc-init" / "scripts" / "init_mukidoc.py"
BUNDLED = ROOT / "skills" / "mukidoc-init" / "assets" / "MUKIDOC_PROTOCOL.md"
REFERENCE = (
    "This project uses MukiDoc: the developer's intent is recorded in `mukidoc/`; "
    "read the protocol `MUKIDOC_PROTOCOL.md` first. "
    "If you have already read the same protocol, do not read it again."
)
CORE = ["OVERVIEW.md", "PHILOSOPHY.md", "ARCHITECTURE.md", "ROADMAP.md"]


def run(target):
    return subprocess.run([sys.executable, str(SCRIPT), str(target)],
                          capture_output=True, text=True)


class InitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def assert_skeleton(self):
        for name in CORE:
            text = (self.root / "mukidoc" / name).read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\ntrust: DRAFT\n---\n# "), name)
        self.assertEqual((self.root / "MUKIDOC_PROTOCOL.md").read_bytes(), BUNDLED.read_bytes())

    def test_empty_project(self):
        result = run(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_skeleton()
        self.assertEqual((self.root / "AGENTS.md").read_text(encoding="utf-8"),
                         "# AGENTS\n\n" + REFERENCE + "\n")
        self.assertIn("MukiDoc 0.", result.stdout)

    def test_agents_with_title(self):
        (self.root / "AGENTS.md").write_text("# My Project\n\nExisting rules.\n", encoding="utf-8")
        self.assertEqual(run(self.root).returncode, 0)
        self.assert_skeleton()
        self.assertEqual((self.root / "AGENTS.md").read_text(encoding="utf-8"),
                         "# My Project\n\n" + REFERENCE + "\n\nExisting rules.\n")

    def test_agents_without_title(self):
        (self.root / "AGENTS.md").write_text("Existing rules.\n", encoding="utf-8")
        self.assertEqual(run(self.root).returncode, 0)
        self.assertEqual((self.root / "AGENTS.md").read_text(encoding="utf-8"),
                         REFERENCE + "\n\nExisting rules.\n")

    def test_existing_doc_root(self):
        (self.root / "mukidoc").mkdir()
        (self.root / "AGENTS.md").write_text("as is\n", encoding="utf-8")
        result = run(self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("mukidoc/", result.stderr)
        self.assertFalse((self.root / "MUKIDOC_PROTOCOL.md").exists())
        self.assertEqual((self.root / "AGENTS.md").read_text(encoding="utf-8"), "as is\n")

    def test_existing_protocol(self):
        (self.root / "MUKIDOC_PROTOCOL.md").write_text("# MUKIDOC_PROTOCOL\n\nMukiDoc 0.5.0\n", encoding="utf-8")
        result = run(self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("0.5.0", result.stderr)
        self.assertFalse((self.root / "mukidoc").exists())
        self.assertFalse((self.root / "AGENTS.md").exists())

    def test_nested_project(self):
        self.assertEqual(run(self.root).returncode, 0)
        child = self.root / "child"
        child.mkdir()
        self.assertEqual(run(child).returncode, 0)
        self.assertTrue((child / "mukidoc" / "OVERVIEW.md").is_file())

    def test_missing_directory(self):
        result = run(self.root / "nope")
        self.assertEqual(result.returncode, 1)
        self.assertFalse((self.root / "nope").exists())


class SyncTest(unittest.TestCase):
    def test_bundled_protocol_matches_source(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "sync_skill_assets.py"), "--check"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
