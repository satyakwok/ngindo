"""Build portable skill evals, validate data, or check saved JSONL responses."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/ngindo"
MODES = "kbbi sopan slow jakarta jaksel gaul jualan developer professional academic humor storytelling custom".split()
PREFIX = {mode: f"Mode {mode}: " for mode in MODES}
PREFIX.update({"en-id": "Terjemahkan ke Indonesia: ", "id-en": "Terjemahkan ke Inggris: "})
# Reserve whole task families, including four modes (6 each) and nine groups of four.
HOLDOUT = {6, 9, 10, 25, 26, 29, 30, 31, 32, 35, 41, 49, 54, 56, 59, 61, 65}
RUBRIC = "naturalness semantic_accuracy context_awareness register_consistency instruction_compliance conciseness factual_preservation".split()
WEIGHTS = (20, 20, 15, 10, 10, 10, 15)
SIZES = {"dev": 180, "test": 60, "lintas": 20, "konteks": 300}


def context_cases(rows):
    seen = set()
    for number, row in enumerate(rows, 1):
        if not row.strip() or row.startswith("#"):
            continue
        fields = row.split("|")
        error = f"konteks.txt:{number}"
        check(len(fields) == 6 and all(s.strip() for s in fields), error)
        key, template, a, goal_a, b, goal_b = fields
        check(re.fullmatch(r"[a-z]+-[a-z]+", key) and key not in seen, error)
        check(template.count("{}") == 1 and a != b and goal_a != goal_b, error)
        seen.add(key)
        for variant, context, goal in (("a", a, goal_a), ("b", b, goal_b)):
            prompt = template.replace("{}", context)
            yield dict(id=f"konteks-{key}-{variant}", prompt=prompt, goal=goal,
                       literals=re.findall(r"`([^`]+)`", prompt), split="konteks")


def cases():
    data = {}
    rows = (ROOT / "scripts/kasus.txt").read_text().splitlines()
    for line, row in enumerate(rows, 1):
        if not row or row.startswith("#"):
            continue
        group, goal, *prompts = row.split("|")
        for raw in prompts:
            name = f"ng-{len(data)+1:03}-{group}"
            data[name] = dict(id=name, prompt=PREFIX.get(group, "") + raw,
                              goal=goal, literals=re.findall(r"`([^`]+)`", raw),
                              split="test" if line in HOLDOUT else "dev")
    for row in (ROOT / "scripts/lintas.txt").read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        name, goal, prompt = row.split("|")
        check(name not in data and re.fullmatch(r"lintas-[a-z-]+", name), name)
        data[name] = dict(id=name, prompt=prompt, goal=goal,
                          literals=re.findall(r"`([^`]+)`", prompt), split="lintas")
    for case in context_cases((ROOT / "scripts/konteks.txt").read_text().splitlines()):
        data[case["id"]] = case
    return data


def files(c):
    name = c["id"]
    expected = c["goal"]
    if c["literals"]:
        expected += " Pertahankan persis: " + ", ".join(c["literals"]) + "."
    return {
        "prompt.md": f"""---
tags: [skill-creator, {c['split']}]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

{c['prompt']}
""",
        "case.yaml": f"""schema_version: "1.1"
name: {name}
expected_outcome: |
  {expected}
""",
        "graders/01-content.md": f"""---
type: llm
focus: trace
weight: 1
---

Nilai jawaban akhir sesuai permintaan pengguna. {expected}
"""}


def check(condition, msg):
    if not condition:
        raise ValueError(msg)


def validate(root):
    if (root / "skills/ngindo/SKILL.md").is_file():
        root = root / "skills/ngindo"
    text = (root / "SKILL.md").read_text()
    check(text.startswith("---\nname: ngindo\ndescription: ") and "\n---\n" in text[4:], "metadata")
    docs = [root / "SKILL.md", root / "terjemah.md"]
    for folder in ("gaya", "rujukan", "terjemah"):
        docs.extend((root / folder).rglob("*.md"))
    for path in docs:
        for ref in re.findall(r"`([\w/-]+\.md)`", path.read_text()):
            check((root / ref).is_file(), f"{path}: {ref}")
    return dict(bytes=len(text.encode()), lines=len(text.splitlines()), runtime_files=len(docs),
                modes=[m for m in MODES if f"`gaya/{m}.md`" in text and (root / f"gaya/{m}.md").exists()])


def fails(case, output):
    errors = []
    if not output.strip():
        errors.append("empty")
    for literal in case["literals"]:
        pattern = r"(?<!\w)" + re.escape(literal) + r"(?!\w)"
        if literal[-1].isdigit():
            pattern += r"(?![.,]\d)"
        if literal[0].isdigit():
            pattern = r"(?<!\d[.,])" + pattern
        if not re.search(pattern, output):
            errors.append("missing " + literal)
    if case["goal"].startswith("Balas maksimal") and len(output.split()) > 6:
        errors.append("too long")
    target = re.match(r"Tepat (\d+) kata\.", case["goal"])
    if target and len(output.split()) != int(target[1]):
        errors.append(f"expected {target[1]} words, got {len(output.split())}")
    return errors


def score(path, selected):
    seen, errors, scores = set(), {}, []
    for line in path.read_text().splitlines():
        row = json.loads(line)
        name = row["id"]
        check(name in selected and name not in seen, f"invalid or repeated id: {name}")
        seen.add(name)
        failures = fails(selected[name], row["output"])
        if failures:
            errors[name] = failures
        if "ratings" in row:
            values = [row["ratings"][key] for key in RUBRIC]
            check(all(type(x) is int and 1 <= x <= 5 for x in values), name)
            check(type(row.get("critical")) is bool, f"{name}: critical required")
            if row["critical"]:
                errors.setdefault(name, []).append("critical")
            scores.append(sum(x*w for x, w in zip(values, WEIGHTS))/100)
    print(json.dumps(dict(outputs=len(seen), expected=len(selected), errors=errors,
                          rated=len(scores), mean_1_to_5=sum(scores)/len(scores) if scores else None)))
    return int(bool(errors) or len(seen) != len(selected))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["build", "check", "export", "score"])
    parser.add_argument("--split", choices=[*SIZES, "all"], default="all")
    parser.add_argument("--answers", type=Path)
    parser.add_argument("--old", type=Path)
    parser.add_argument("--ids", nargs="+", help="Subset for exploratory runs")
    args = parser.parse_args()
    data = cases()
    check(len({c["prompt"] for c in data.values()}) == len(data) == sum(SIZES.values()), "dataset size or duplicate")
    for split, size in SIZES.items():
        check(sum(c["split"] == split for c in data.values()) == size, split)
    selected = {k:v for k,v in data.items() if args.split in ("all", v["split"])}
    if args.ids:
        selected = {name:selected[name] for name in args.ids}
    if args.action == "score":
        if not args.answers:
            parser.error("--answers required")
        return score(args.answers, selected)
    if args.action == "export":
        for case in selected.values():
            print(json.dumps({k: case[k] for k in ("id", "prompt")}, ensure_ascii=False))
        return 0
    if args.old:
        print("baseline", validate(args.old))
    current = validate(SKILL)
    print("candidate", current)
    check(current["modes"] == MODES, "mode routing")
    for name, case in selected.items():
        for f, text in files(case).items():
            path = ROOT / "evals" / name / f
            if args.action == "build":
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
            check(path.read_text() == text, str(path))
    print(len(selected), "case definitions checked; no model calls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
