const test = require('node:test');
const assert = require('node:assert/strict');
require('../src/core.js');
const { validate, hitTest, classify, screenId } = globalThis.ProtoCore;

const hot = (o = {}) => ({ x: 0.1, y: 0.1, w: 0.2, h: 0.2, gesture: 'tap', to: 'J1-02', ...o });
const project = (hotspots = [hot()]) => ({
  format: 'screen-proto@1', title: 't', start: 'J1-01',
  screens: [{ id: 'J1-01', label: 'a', img: 'data:,', hotspots },
            { id: 'J1-02', label: 'b', img: 'data:,', hotspots: [] }],
});

test('valid project has no errors', () => assert.deepEqual(validate(project()), []));
test('hotspot to a missing screen is named', () => assert.match(validate(project([hot({ to: 'J9-09' })])).join(), /J9-09/));
test('null target is allowed', () => assert.deepEqual(validate(project([hot({ to: null })])), []));
test('hotspot outside the image is an error', () => assert.match(validate(project([hot({ x: 0.9, w: 0.2 })])).join(), /outside/));
test('duplicate screen id and missing start are errors', () => {
  const p = project(); p.screens[1].id = 'J1-01'; p.screens[0].hotspots = []; p.start = 'J0-00';
  const e = validate(p).join();
  assert.match(e, /twice/); assert.match(e, /J0-00/);
});
test('smallest hotspot wins; other gesture gives null', () => {
  const s = { hotspots: [hot({ x: 0, y: 0, w: 1, h: 1, to: 'big' }), hot({ to: 'small' })] };
  assert.equal(hitTest(s, 0.15, 0.15, 'tap').to, 'small');
  assert.equal(hitTest(s, 0.15, 0.15, 'swipe-up'), null);
});
test('classify', () => {
  assert.equal(classify(3, 4), 'tap');
  assert.equal(classify(0, -60), 'swipe-up');
  assert.equal(classify(0, 60), 'swipe-down');
  assert.equal(classify(60, 10), null);
});
test('screenId pads to two digits', () => { assert.equal(screenId('J1', 1), 'J1-01'); assert.equal(screenId('J2', 12), 'J2-12'); });
test('a second tap within 300 ms is a repeat', () => {
  const { repeated } = globalThis.ProtoCore;
  assert.equal(repeated(null, 1000), false);
  assert.equal(repeated(1000, 1299), true);
  assert.equal(repeated(1000, 1300), false);
});
test('mouse wheel and keys become swipes, once per flick', () => {
  const { wheelGesture } = globalThis.ProtoCore;
  assert.equal(wheelGesture(100, null, 1000), 'swipe-up');
  assert.equal(wheelGesture(-100, null, 1000), 'swipe-down');
  assert.equal(wheelGesture(5, null, 1000), null);
  assert.equal(wheelGesture(100, 900, 1000), null);
  assert.equal(wheelGesture(100, 500, 1000), 'swipe-up');
});
