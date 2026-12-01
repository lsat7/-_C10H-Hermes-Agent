---
name: c10h-deliverable-audit
description: Check a C10H folder for six files, naming, and logs.
version: 0.1.0
author: Hermes
metadata:
  hermes:
    tags: [C10H, Audit, Deliverables, Naming]
    category: productivity
---
# C10H Deliverable Audit
Read-only check of one C10H folder: the six required deliverables, `lsa_C10H_*`
naming, and an AI log. It never creates or renames files. Stdlib only.
## When to Use
- Before submitting or re-submitting a C10H challenge folder.
- When a reviewer flags a missing deliverable or a wrong filename.
## Prerequisites
`python --version` reports 3.9+. No network, keys, or installs.
## How to Run
Invoke `scripts/check_c10h.py` through the `terminal` tool:
`python scripts/check_c10h.py "<folder>"`
## Quick Reference
- Six: `*_安装记录.md` `*_demo.*` `*_配置说明.md` `<skill dir>/` `*_AI日志.md` `*_拿来说明.md`
- Naming: `lsa_C10H_内容描述.扩展名`; exit 0 pass, 1 defects, 2 bad path.
## Procedure
1. List the folder via `search_files(target='files')`.
2. Run the script and capture its exact PASS/FAIL lines.
3. Check all six classes, including the custom-skill directory.
4. Flag any core file not starting `lsa_C10H_`; do not rename unasked.
5. Report each defect with its path as VERIFIED; never infer a pass.
## Pitfalls
- The skill deliverable is a directory; `AAR.md` is optional, not a seventh file.
- An AI log with no `YYYY-MM-DD` turn marker fails; a stub is a red flag.
## Verification
`python scripts/check_c10h.py <folder>` exits 0 and prints `PASS 6/6 + naming + AI log`.
