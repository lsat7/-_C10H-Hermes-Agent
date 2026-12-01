#!/usr/bin/env bash
# Read-only Hermes evidence collector. No secrets are printed.
set -u

HOME_DIR="${HERMES_HOME:-$HOME/.hermes}"
echo "HERMES_HOME=$HOME_DIR"

echo "--- environment ---"
uname -a 2>/dev/null || true
python3 --version 2>&1 || true
node --version 2>&1 || true
git --version 2>&1 || true

echo "--- hermes executable ---"
if command -v hermes >/dev/null 2>&1; then
  echo "hermes=$(command -v hermes)"
  hermes --version 2>&1 || true
  hermes doctor 2>&1 || true
else
  echo "hermes=NOT_FOUND"
fi

echo "--- paths ---"
for p in SOUL.md memories/MEMORY.md memories/USER.md state.db skills cron/jobs.json; do
  if [ -e "$HOME_DIR/$p" ]; then
    echo "PRESENT $p"
  else
    echo "MISSING $p"
  fi
done

echo "--- credential presence ---"
for v in OPENROUTER_API_KEY OPENAI_API_KEY ANTHROPIC_API_KEY NOUS_API_KEY; do
  if [ -n "${!v:-}" ]; then echo "$v=SET"; else echo "$v=UNSET"; fi
done
