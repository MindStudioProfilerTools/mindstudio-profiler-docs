from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPTS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS_ROOT))

import build_docs  # noqa: E402


class BuildDocsTests(unittest.TestCase):
    def run_git(self, directory: Path, *args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(directory), *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    def test_export_binary_file_preserves_existing_file_when_source_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            repo = root / "repo"
            repo.mkdir()
            destination = root / "asset.bin"
            destination.write_bytes(b"existing asset")

            with self.assertRaises(subprocess.CalledProcessError):
                build_docs.export_binary_file(repo, "master", "missing.bin", destination)

            self.assertEqual(destination.read_bytes(), b"existing asset")

    def test_export_latest_branch_fetches_tip_and_replaces_destination_atomically(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            upstream = root / "upstream.git"
            source = root / "source"
            checkout = root / "checkout"
            destination = root / "exported"

            self.run_git(root, "init", "--bare", str(upstream))
            self.run_git(root, "init", str(source))
            self.run_git(source, "config", "user.email", "docs-test@example.com")
            self.run_git(source, "config", "user.name", "Docs Test")
            (source / "docs" / "zh").mkdir(parents=True)
            (source / "docs" / "zh" / "index.md").write_text("# latest\n", encoding="utf-8")
            self.run_git(source, "add", ".")
            self.run_git(source, "commit", "-m", "initial")
            self.run_git(source, "branch", "-M", "master")
            self.run_git(source, "remote", "add", "origin", str(upstream))
            self.run_git(source, "push", "-u", "origin", "master")
            self.run_git(root, "clone", str(upstream), str(checkout))

            destination.mkdir()
            (destination / "old.md").write_text("old\n", encoding="utf-8")
            sha = build_docs.export_latest_branch(checkout, "master", "docs/zh", destination)

            self.assertEqual((destination / "index.md").read_text(encoding="utf-8"), "# latest\n")
            self.assertFalse((destination / "old.md").exists())
            self.assertEqual(sha, self.run_git(checkout, "rev-parse", "origin/master"))


if __name__ == "__main__":
    unittest.main()
