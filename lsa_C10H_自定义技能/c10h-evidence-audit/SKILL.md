---
name: c10h-evidence-audit
description: Audit a Hermes install and emit a C10H evidence manifest.
version: 1.0.0
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [hermes, c10h, evidence, troubleshooting]
    category: productivity
    requires_toolsets: [terminal, file]
---

# C10H Evidence Audit

## When to Use

Use this skill when you need to prove what was actually installed, configured,
and verified for the C10H challenge, especially after partial failures.

## Procedure

1. Resolve `HERMES_HOME`. On native Windows it defaults to `%LOCALAPPDATA%\hermes`;
   on Linux/macOS/WSL2 it defaults to `~/.hermes`.
2. Run the read-only checks in `scripts/check_hermes.sh` (or their Windows
   PowerShell equivalents). Record exact stdout/stderr, never paraphrase.
3. Check these paths and classify each as PRESENT / MISSING / UNREADABLE:
   - `$HERMES_HOME/SOUL.md`
   - `$HERMES_HOME/memories/MEMORY.md`
   - `$HERMES_HOME/memories/USER.md`
   - `$HERMES_HOME/state.db`
   - `$HERMES_HOME/skills/`
   - `$HERMES_HOME/cron/jobs.json`
4. Run `hermes --version`, `hermes doctor`, and `hermes tools` only if the
   executable is available. If a command fails, capture the error verbatim.
5. Fill `templates/evidence_manifest.md`. Mark every item as VERIFIED,
   DOC-DERIVED, NOT EXECUTED, or BLOCKED.
6. Cross-check deliverable naming against `lsa_C10H_*` and `AAR.md`.

## Pitfalls

- Do not claim a successful install from a downloaded installer alone.
- Do not write API keys into the manifest. Print only SET / UNSET.
- `SOUL.md` is loaded only from `HERMES_HOME`, not the current directory.
- Native Windows paths differ from the challenge's older Linux/macOS/WSL2 text.
- A frozen memory snapshot means new `MEMORY.md` entries appear next session.

## Verification

The audit is complete when the manifest contains: environment facts, command
transcripts, path status, credential presence (SET/UNSET only), and a clear
list of unexecuted steps.
