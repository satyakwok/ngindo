"""Build UTF-8 chat guides from the same files used by agents."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/ngindo"
OUTPUT = ROOT / "chat"


def guides():
    main = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    core = main.split("## Aturan inti\n", 1)[1].split("\n## Baca situasinya", 1)[0]
    intro = ("Gunakan Ngindo untuk tugas bahasa Indonesia di percakapan ini. "
             "Jika belum ada tugas, cukup jawab “Siap”.\n")
    license_text = (SKILL / "LICENSE").read_text(encoding="utf-8")
    yield "ngindo-ringkas.txt", intro + core + "\n===== LICENSE =====\n" + license_text
    sections = [intro, "===== SKILL.md =====", main.split("\n---\n", 1)[1]]
    for path in sorted(SKILL.rglob("*.md")):
        if path != SKILL / "SKILL.md":
            name = path.relative_to(SKILL).as_posix()
            sections.extend([f"===== {name} =====", path.read_text(encoding="utf-8")])
    sections.extend(["===== LICENSE =====", license_text])
    yield "ngindo.txt", "\n".join(sections)


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    for name, text in guides():
        (OUTPUT / name).write_text(text, encoding="utf-8", newline="\n")
