const test = require('node:test');
const assert = require('node:assert/strict');
require('../src/core.js'); require('../src/edit.js');
const { newProject, nextId, labelFromName, rectFrom, moveRect, addScreen, removeScreen } = globalThis.ProtoEdit;

test('next id follows the highest number of that journey', () => {
  assert.equal(nextId([{ id: 'J1-01' }, { id: 'J1-07' }, { id: 'J2-02' }], 'J1'), 'J1-08');
  assert.equal(nextId([], 'J3'), 'J3-01');
});
test('label comes from the file name', () => assert.equal(labelFromName('03-choose-delivery-address.jpg'), 'Choose delivery address'));
test('rectangle from any drag direction stays inside the image', () => {
  assert.deepEqual(rectFrom({ x: 0.5, y: 0.5 }, { x: -0.2, y: 0.25 }), { x: 0, y: 0.25, w: 0.5, h: 0.25 });
});
test('moving a hotspot cannot push it off the image', () => {
  assert.deepEqual(moveRect({ x: 0.5, y: 0.5, w: 0.25, h: 0.25 }, 1, -1), { x: 0.75, y: 0, w: 0.25, h: 0.25 });
});
test('first screen added becomes the start', () => {
  const p = newProject(); const s = addScreen(p, 'J1', 'a.jpg', 'data:,');
  assert.equal(p.start, s.id);
});
test('removing a linked screen leaves the link so export is refused', () => {
  const p = newProject(); addScreen(p, 'J1', 'a', 'data:,'); addScreen(p, 'J1', 'b', 'data:,');
  p.screens[0].hotspots.push({ x: 0, y: 0, w: 1, h: 1, gesture: 'tap', to: 'J1-02' });
  removeScreen(p, 'J1-02');
  assert.match(globalThis.ProtoCore.validate(p).join(), /J1-01 hotspot 1 points to missing screen J1-02/);
});
test('removing the start screen moves the start', () => {
  const p = newProject(); addScreen(p, 'J1', 'a', 'data:,'); addScreen(p, 'J1', 'b', 'data:,');
  removeScreen(p, 'J1-01'); assert.equal(p.start, 'J1-02');
});
