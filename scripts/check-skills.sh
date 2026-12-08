#!/bin/sh
# Checks the prototype plugin's skills. Silent = pass.
cd "$(dirname "$0")/.." || exit 1
rc=0; bad() { echo "$1: $2"; rc=1; }
grep -q '"./plugins/prototype"' .claude-plugin/marketplace.json || bad marketplace.json "prototype plugin not listed"
[ -d plugins/prototype/skills ] || bad plugins/prototype "no skills"
for f in plugins/prototype/skills/*/SKILL.md; do
  [ -f "$f" ] || continue
  n=$(basename "$(dirname "$f")")
  grep -qx "name: $n" "$f" || bad "$f" "name is not the folder name"
  grep -q '^description: "Use when' "$f" || bad "$f" "description must start with Use when"
  grep -qx 'license: MIT' "$f" || bad "$f" "no license"
  [ "$n" = screenshot-prototype ] || [ "$(wc -l < "$f")" -le 40 ] || bad "$f" "longer than 40 lines"
done
exit $rc
