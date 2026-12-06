#!/usr/bin/env node
// Check an exported prototype: node review.js prototype.html [from:to ...]
const fs = require('node:fs');
const path = require('node:path');
require(path.join(__dirname, '../app/src/core.js'));
require(path.join(__dirname, '../app/src/export.js'));

function route(project, from, to) {
  const byId = new Map(project.screens.map((s) => [s.id, s]));
  if (!byId.has(from)) return null;
  const queue = [[from]], seen = new Set([from]);
  while (queue.length) {
    const p = queue.shift(), last = p[p.length - 1];
    if (last === to) return p;
    for (const h of byId.get(last).hotspots) {
      if (byId.has(h.to) && !seen.has(h.to)) { seen.add(h.to); queue.push([...p, h.to]); }
    }
  }
  return null;
}

function analyse(project, routes = []) {
  const [width, height] = [375, 812]; // a common phone, in CSS px
  const small = [];
  for (const s of project.screens) {
    s.hotspots.forEach((h, i) => {
      const w = Math.round(h.w * width), tall = Math.round(h.h * height);
      if (h.gesture === 'tap' && (w < 24 || tall < 24)) small.push(`${s.id} hotspot ${i + 1}: ${w}x${tall} px`);
    });
  }
  return {
    errors: globalThis.ProtoCore.validate(project),
    unreachable: project.screens.filter((s) => !route(project, project.start, s.id)).map((s) => s.id),
    deadEnds: project.screens.filter((s) => !s.hotspots.some((h) => h.to !== null)).map((s) => s.id),
    small,
    routes: routes.map(([from, to]) => ({ from, to, path: route(project, from, to) })),
  };
}

module.exports = { analyse };

if (require.main === module) {
  const [file, ...pairs] = process.argv.slice(2);
  if (!file) { console.error('usage: node review.js prototype.html [from:to ...]'); process.exit(2); }
  const r = analyse(globalThis.ProtoExport.readHtml(fs.readFileSync(file, 'utf8')), pairs.map((p) => p.split(':')));
  const list = (name, items) => console.log(`${name}: ${items.length ? items.join('; ') : 'none'}`);
  list('Errors', r.errors); list('Unreachable from start', r.unreachable);
  list('Dead ends (nothing leads on)', r.deadEnds); list('Tap areas under 24 px', r.small);
  for (const x of r.routes) console.log(`Route ${x.from} -> ${x.to}: ${x.path ? x.path.join(' ') : 'NO ROUTE'}`);
  process.exit(r.errors.length || r.routes.some((x) => !x.path) ? 1 : 0);
}
