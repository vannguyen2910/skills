# Run: bash scripts/test.sh
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d)/p; fail=0
t() { if eval "$2" >/dev/null 2>&1; then echo "ok   $1"; else echo "FAIL $1"; fail=1; fi; }
t "setup runs"                'node "$here/setup.js" "$d"'
t "fresh project passes"      '[ -z "$(node "$d/design-system/tests/check.js")" ] && node "$d/design-system/tests/check.js"'
echo "mine" > "$d/AGENTS.md"
t "rerun keeps my files"      'node "$here/setup.js" "$d" && [ "$(cat "$d/AGENTS.md")" = mine ]'
t "unlisted rule is reported" '! node "$d/design-system/tests/check.js"'
cp "$here/../assets/AGENTS.md" "$d/AGENTS.md"
echo '<p style="color:#fff">x</p>' > "$d/screens/a.html"
t "hard-coded colour fails"   'node "$d/design-system/tests/check.js" | grep -q "screens/a.html:1 #fff"'
t "no folder given fails"     '! node "$here/setup.js"'
exit $fail
