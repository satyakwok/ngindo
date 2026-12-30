"""Local checks. Set NGINDO_NPX=1 to test the npm installer in a sandbox."""
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from benchmark import ROOT, SKILL, MODES, validate
from portable import OUTPUT, guides


def contents(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


class PackageTest(unittest.TestCase):
    def test_shared_instructions(self):
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text), 1500)
        self.assertIn("`skills/ngindo/SKILL.md`", text)
        self.assertIn("`ngindo`", text)

    def test_chat_guides(self):
        files = dict(guides())
        for name, text in files.items():
            self.assertEqual((OUTPUT / name).read_text(encoding="utf-8"), text)
            self.assertTrue(text.endswith((SKILL / "LICENSE").read_text(encoding="utf-8")))
        short, full = files["ngindo-ringkas.txt"], files["ngindo.txt"]
        core = short.split("\n", 1)[1].split("===== LICENSE")[0].strip()
        self.assertTrue(core and core in full)
        self.assertNotIn(".md", short)
        self.assertLess(len(short.split("===== LICENSE")[0]), 3500)
        self.assertLess(len(short.encode("utf-8")), 4500)
        for path in SKILL.rglob("*.md"):
            marker = f"===== {path.relative_to(SKILL).as_posix()} ====="
            self.assertEqual(full.count(marker), 1)
            if path.name != "SKILL.md":
                self.assertIn(marker + "\n" + path.read_text(encoding="utf-8"), full)

    def test_manual_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "my skills"
            cmd = ["sh", str(ROOT / "pasang.sh"), str(target)]
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertEqual(contents(target / "ngindo"), contents(SKILL))
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)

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
