#!/usr/bin/env python3
"""Read-only audit of a C10H deliverable folder.

Checks the six required deliverables, lsa_C10H_* naming on core files,
and that the AI log contains at least one dated turn marker.

Exit codes: 0 pass, 1 defects, 2 bad path.
Stdlib only: pathlib, re, sys.
"""
import re
import sys
from pathlib import Path

PREFIX = "lsa_C10H_"
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")

# (label, kind, substring matcher). kind: "file" or "skilldir".
REQUIRED = [
    ("安装记录 install record", "file", "安装记录", ".md"),
    ("demo", "file", "demo", None),
    ("配置说明 config notes", "file", "配置说明", ".md"),
    ("自定义技能 custom skill", "skilldir", "自定义技能", None),
    ("AI日志 AI log", "file", "AI日志", ".md"),
    ("拿来说明 adoption notes", "file", "拿来说明", ".md"),
]


def classify(entries, sub, suffix):
    hits = []
    for p in entries:
        name = p.name
        if sub.lower() not in name.lower():
            continue
        if suffix and not name.lower().endswith(suffix):
            continue
        hits.append(p)
    return hits


def skill_dirs(entries, sub):
    out = []
    for p in entries:
        if not p.is_dir():
            continue
        # Accept a skill folder directly, or a container folder holding one
        # or more nested skill folders (the C10H "自定义技能/" layout).
        has_skill = (p / "SKILL.md").is_file() or any(
            (child / "SKILL.md").is_file()
            for child in p.iterdir()
            if child.is_dir()
        )
        if has_skill and (not sub or sub.lower() in p.name.lower()):
            out.append(p)
    return out


def main(argv):
    if len(argv) != 2:
        print("usage: check_c10h.py <folder>")
        return 2
    root = Path(argv[1]).expanduser()
    if not root.is_dir():
        print(f"ERROR bad path: {root}")
        return 2

    entries = sorted(root.iterdir(), key=lambda p: p.name.lower())
    problems, passes, extras = [], [], []

    for label, kind, sub, suffix in REQUIRED:
        hits = skill_dirs(entries, sub) if kind == "skilldir" else classify(entries, sub, suffix)
        if not hits:
            problems.append(f"MISSING {label}: expected *{sub}*")
            continue
        core = [p for p in hits if p.name.startswith(PREFIX)]
        if not core and kind == "file":
            problems.append(f"NAMING  {label}: {hits[0].name} (want {PREFIX}...)")
        elif not core and kind == "skilldir" and not hits[0].name.startswith(PREFIX):
            # A skill folder may live under a lsa_C10H_* parent; warn, don't fail.
            extras.append(f"note    skill dir '{hits[0].name}' lacks {PREFIX} prefix")
        passes.append(f"OK      {label}: {hits[0].name}")

    log = classify(entries, "AI日志", ".md")
    if log:
        try:
            text = log[0].read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            problems.append(f"UNREADABLE AI log: {exc}")
        else:
            if not DATE_RE.search(text):
                problems.append(f"AI LOG  {log[0].name} has no YYYY-MM-DD turn marker")
            else:
                passes.append(f"OK      AI log dated: {log[0].name}")

    for p in entries:
        if p.name.startswith(PREFIX) or p.name in {".git", ".gitignore", "README.md"}:
            continue
        extras.append(f"extra   {p.name} (not required; naming not enforced)")
    for line in passes:
        print(line)
    for line in problems:
        print(line)
    for line in extras:
        print(line)

    if problems:
        print(f"FAIL {len(problems)} defect(s)")
        return 1
    print("PASS 6/6 + naming + AI log")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass
    sys.exit(main(sys.argv))
