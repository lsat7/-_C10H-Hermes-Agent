# Evidence Checklist

## Required evidence

| Check | Command / path | Status label |
|---|---|---|
| OS | `uname -a` or `systeminfo` | VERIFIED |
| Python | `python3 --version` | VERIFIED |
| Node | `node --version` | VERIFIED |
| Git | `git --version` | VERIFIED |
| Hermes executable | `command -v hermes` / `Get-Command hermes` | VERIFIED |
| Hermes version | `hermes --version` | VERIFIED / BLOCKED |
| Tool count | `hermes tools` | VERIFIED / BLOCKED |
| SOUL.md | `$HERMES_HOME/SOUL.md` | PRESENT / MISSING |
| MEMORY.md | `$HERMES_HOME/memories/MEMORY.md` | PRESENT / MISSING |
| USER.md | `$HERMES_HOME/memories/USER.md` | PRESENT / MISSING |
| Session DB | `$HERMES_HOME/state.db` | PRESENT / MISSING |
| Skills | `$HERMES_HOME/skills/` | PRESENT / MISSING |
| Cron jobs | `$HERMES_HOME/cron/jobs.json` | PRESENT / MISSING |
| Credentials | provider env vars, SET / UNSET only | VERIFIED |

## Never include

- API keys, tokens, raw `.env` contents.
- Screenshots of a successful chat that did not happen.
- PR links that were not created.
- Claims of 3-day memory use without three dated sessions.
