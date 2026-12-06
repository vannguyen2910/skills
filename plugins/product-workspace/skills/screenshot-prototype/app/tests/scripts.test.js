const test = require('node:test');
const assert = require('node:assert/strict');
require('../src/core.js'); require('../src/export.js');
const { analyse } = require('../../scripts/review.js');
const { toProject } = require('../../scripts/make.js');

const spot = (o) => ({ x: 0, y: 0, w: 0.5, h: 0.5, gesture: 'tap', to: null, ...o });
const project = { format: 'screen-proto@1', title: 't', start: 'A', screens: [
  { id: 'A', label: 'a', img: 'data:,', hotspots: [spot({ to: 'B' }), spot({ w: 0.05, h: 0.02 })] },
  { id: 'B', label: 'b', img: 'data:,', hotspots: [spot({ gesture: 'swipe-up', w: 1, h: 1 })] },
  { id: 'C', label: 'c', img: 'data:,', hotspots: [] }] };

test('review names unreachable screens, dead ends and small tap areas', () => {
  const r = analyse(project);
  assert.deepEqual(r.errors, []);
  assert.deepEqual(r.unreachable, ['C']);
  assert.deepEqual(r.deadEnds, ['B', 'C']);
  assert.deepEqual(r.small, ['A hotspot 2: 19x16 px']);
});
test('review gives the shortest route or null', () => {
  assert.deepEqual(analyse(project, [['A', 'B'], ['A', 'C']]).routes.map((x) => x.path), [['A', 'B'], null]);
});
test('make builds a project from a spec, loading each image once per screen', () => {
  const p = toProject({ title: 'T', screens: [{ id: 'J1-01', image: 'a.jpg' }, { id: 'J1-02', label: 'Two', image: 'b.jpg' }] }, (f) => `data:${f}`);
  assert.equal(p.start, 'J1-01');
  assert.deepEqual(p.screens[0], { id: 'J1-01', label: 'A', img: 'data:a.jpg', hotspots: [] });
  assert.equal(p.screens[1].label, 'Two');
});
