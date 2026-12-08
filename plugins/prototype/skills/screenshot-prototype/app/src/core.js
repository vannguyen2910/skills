// Pure prototype logic. Classic script (sets globalThis.ProtoCore) so exports can inline it.
(function () {
  const TAP_SLOP = 24; // px of movement still counted as a tap
  const GESTURES = ['tap', 'swipe-up', 'swipe-down'];

  function validate(p) {
    const errors = [], ids = new Set();
    if (!p.screens || !p.screens.length) return ['Add at least one screen'];
    for (const s of p.screens) {
      if (ids.has(s.id)) errors.push(`Screen id ${s.id} is used twice`);
      ids.add(s.id);
    }
    if (!ids.has(p.start)) errors.push(`Start screen ${p.start} does not exist`);
    for (const s of p.screens) {
      s.hotspots.forEach((h, i) => {
        const where = `${s.id} hotspot ${i + 1}`;
        if (h.to !== null && !ids.has(h.to)) errors.push(`${where} points to missing screen ${h.to}`);
        const inside = [h.x, h.y, h.w, h.h].every(Number.isFinite) &&
          h.x >= 0 && h.y >= 0 && h.w > 0 && h.h > 0 && h.x + h.w <= 1.0001 && h.y + h.h <= 1.0001;
        if (!inside) errors.push(`${where} is outside the image`);
        if (!GESTURES.includes(h.gesture)) errors.push(`${where} has unknown gesture ${h.gesture}`);
      });
    }
    return errors;
  }

  function hitTest(screen, x, y, gesture) {
    return screen.hotspots
      .filter((h) => h.gesture === gesture && x >= h.x && x <= h.x + h.w && y >= h.y && y <= h.y + h.h)
      .sort((a, b) => a.w * a.h - b.w * b.h)[0] || null;
  }

  function classify(dx, dy) {
    if (Math.hypot(dx, dy) <= TAP_SLOP) return 'tap';
    if (Math.abs(dy) > TAP_SLOP && Math.abs(dy) > Math.abs(dx)) return dy < 0 ? 'swipe-up' : 'swipe-down';
    return null;
  }

  const repeated = (last, now) => last !== null && now - last < 300; // double tap

  // a wheel flick or key press on a desktop; positive deltaY moves the content up
  const wheelGesture = (deltaY, lastAt, now) => (Math.abs(deltaY) < 20 || (lastAt !== null && now - lastAt < 400) ? null : deltaY > 0 ? 'swipe-up' : 'swipe-down');

  const screenId = (code, n) => `${code}-${String(n).padStart(2, '0')}`;

  globalThis.ProtoCore = { validate, hitTest, classify, repeated, wheelGesture, screenId };
})();
