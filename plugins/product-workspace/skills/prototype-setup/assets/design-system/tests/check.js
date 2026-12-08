// Run: node design-system/tests/check.js (silent = pass)
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
const list = (dir, ...ext) => fs.existsSync(path.join(root, dir))
  ? fs.readdirSync(path.join(root, dir)).filter(f => ext.some(e => f.endsWith(e))).map(f => `${dir}/${f}`) : [];
let bad = 0;
const fail = (f, msg) => { console.log(`${f} ${msg}`); bad++; };
const tokens = new Set(read('design-system/tokens/tokens.css').match(/--[\w-]+(?=\s*:)/g));
// colours and sizes only from tokens.css
for (const f of [...list('design-system/components', '.css', '.js'), ...list('templates', '.css', '.js', '.html'), ...list('screens', '.css', '.js', '.html')])
  read(f).split('\n').forEach((line, i) => [
    ...(line.match(/#[0-9a-fA-F]{3,8}\b(?![\w-])|rgba?\(/g) || []),
    ...(line.match(/(?<![\w.-])\d*\.?\d+px/g) || []).filter(v => !['0px', '1px', '2px'].includes(v)),
    ...[...line.matchAll(/var\((--[\w-]+)(?=[),])/g)].filter(m => !tokens.has(m[1])).map(m => m[1]),
  ].forEach(v => fail(`${f}:${i + 1}`, v)));
// rules/ and the AGENTS.md index must not drift apart
const index = read('AGENTS.md'), rules = list('rules', '.md');
for (const name of ['scope', 'tokens', 'components', 'layout', 'data-and-content', 'states', 'accessibility', 'done'])
  if (!rules.includes(`rules/${name}.md`)) fail(`rules/${name}.md`, 'missing');
for (const f of rules) {
  const lines = read(f).trimEnd().split('\n');
  for (const h of ['## Do', "## Don't", '## Check']) if (!lines.includes(h)) fail(f, 'no ' + h);
  if (lines.length > 25) fail(f, 'longer than 25 lines');
  if (!index.includes(f)) fail(f, 'not listed in AGENTS.md');
}
process.exit(bad ? 1 : 0);
