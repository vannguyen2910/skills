#!/usr/bin/env node
// Build a prototype from a spec: node make.js spec.json out.html
// spec: { title, start?, screens: [{ id, label?, image, hotspots? }] }; image paths are relative to the spec.
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const app = path.join(__dirname, '../app/src/');
for (const f of ['core.js', 'export.js', 'edit.js']) require(app + f);

function toProject(spec, loadImage) {
  const screens = spec.screens.map((s) => ({ id: s.id, label: s.label || globalThis.ProtoEdit.labelFromName(s.image),
    img: loadImage(s.image), hotspots: s.hotspots || [] }));
  return { format: 'screen-proto@1', title: spec.title, start: spec.start || screens[0]?.id || '', screens };
}

module.exports = { toProject };

if (require.main === module) {
  const [specFile, out] = process.argv.slice(2);
  if (!out) { console.error('usage: node make.js spec.json out.html'); process.exit(2); }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'proto-'));
  const loadImage = (image) => { // shortcut: resizes with macOS sips; use the builder page on other systems
    const target = path.join(tmp, 'i.jpg');
    execFileSync('sips', ['--resampleWidth', '780', '-s', 'format', 'jpeg', '-s', 'formatOptions', '85',
      path.resolve(path.dirname(specFile), image), '--out', target], { stdio: 'ignore' });
    return `data:image/jpeg;base64,${fs.readFileSync(target).toString('base64')}`;
  };
  const project = toProject(JSON.parse(fs.readFileSync(specFile, 'utf8')), loadImage);
  const read = (f) => fs.readFileSync(app + f, 'utf8');
  fs.writeFileSync(out, globalThis.ProtoExport.buildHtml(project, { core: read('core.js'), runtime: read('runtime.js') }), { flag: 'wx' });
  fs.rmSync(tmp, { recursive: true });
  console.log(`wrote ${out} (${project.screens.length} screens)`);
}
