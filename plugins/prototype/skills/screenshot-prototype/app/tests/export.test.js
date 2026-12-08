const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
require('../src/core.js');
require('../src/export.js');
const { buildHtml, readHtml } = globalThis.ProtoExport;
const src = () => ({ core: fs.readFileSync('src/core.js', 'utf8'), runtime: fs.readFileSync('src/runtime.js', 'utf8') });
const project = () => ({ format: 'screen-proto@1', title: 'T </title>', start: 'J1-01', screens: [
  { id: 'J1-01', label: '</script><b>', img: 'data:image/jpeg;base64,AAAA', hotspots: [] }] });

test('export reads back unchanged, even with </script> in a label', () => assert.deepEqual(readHtml(buildHtml(project(), src())), project()));
test('export makes no outside requests', () => assert.doesNotMatch(buildHtml(project(), src()), /https?:\/\//));
test('invalid project is refused with the reason', () => {
  const p = project(); p.start = 'J9-09';
  assert.throws(() => buildHtml(p, src()), /J9-09/);
});
test('a file without prototype data is refused', () => assert.throws(() => readHtml('<p>'), /not a prototype/i));
