"""Local checks. Set NGINDO_NPX=1 to test the npm installer in a sandbox."""
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from benchmark import ROOT, SKILL, MODES, validate


def contents(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


class PackageTest(unittest.TestCase):
    def test_package(self):
        self.assertEqual(list(ROOT.glob("skills/*/SKILL.md")), [SKILL / "SKILL.md"])
        self.assertFalse((ROOT / "SKILL.md").exists())
        self.assertEqual({p.name for p in SKILL.iterdir()},
                         {"LICENSE", "SKILL.md", "gaya", "terjemah.md", "terjemah", "rujukan"})
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (SKILL / "LICENSE").read_bytes())
        for p in SKILL.rglob("*"):
            self.assertFalse(p.is_symlink(), p)
            if p.is_file() and p.name != "LICENSE":
                self.assertEqual(p.suffix, ".md", p)
        self.assertEqual(validate(ROOT)["modes"], MODES)
        self.assertEqual(validate(ROOT), validate(SKILL))

    def test_markdown(self):
        for folder in [ROOT, ROOT / "docs", ROOT / "examples", *[p for p in SKILL.rglob("*") if p.is_dir()], SKILL]:
            for path in folder.glob("*.md"):
                text = path.read_text(encoding="utf-8")
                self.assertEqual(len(re.findall(r"^```", text, re.M)) % 2, 0, path)
                for link in re.findall(r"\]\(([^)\s]+)\)", text):
                    url = urlsplit(link)
                    if not url.scheme and url.path:
                        self.assertTrue((path.parent / unquote(url.path)).exists(), (path, link))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"^\| `(\w+)` \|", readme, re.M)), set(MODES))

    @unittest.skipUnless(os.environ.get("NGINDO_NPX") == "1", "requires Node and npm registry")
    def test_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            project = home / "sample project"
            project.mkdir()
            (project / "package.json").write_text("{}")
            env = dict(PATH=os.environ["PATH"], HOME=tmp, CI="true", DO_NOT_TRACK="1",
                       npm_config_cache=str(home / "cache"), npm_config_ignore_scripts="true")
            cmd = ["npx", "-y", "skills@1.13.1", "add", str(ROOT)]
            subprocess.run([*cmd, "--list"], cwd=project, env=env, timeout=90, check=True)
            subprocess.run([*cmd, "--skill", "ngindo", "--copy", "-y", "-a",
                            "codex", "claude-code", "cursor", "gemini-cli", "opencode"],
                           cwd=project, env=env, check=True, timeout=90)
            expected = contents(SKILL)
            for parent in [".agents", ".claude"]:
                installed = project / parent / "skills/ngindo"
                actual = contents(installed)
                self.assertEqual(set(actual), set(expected))
                for name, data in expected.items():
                    self.assertEqual(actual[name], data, name)
                self.assertEqual(validate(installed), validate(SKILL))
            print(f"Verified two installations of {len(expected)} files each.")


if __name__ == "__main__":
    unittest.main()
