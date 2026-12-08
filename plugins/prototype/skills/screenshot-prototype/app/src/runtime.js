// Plays an exported prototype and reports what happens through postMessage.
(function () {
  const { hitTest, classify, repeated } = globalThis.ProtoCore;
  const project = JSON.parse(document.getElementById('proto-data').textContent);
  const box = document.getElementById('screen');
  const img = box.querySelector('img');
  const toast = document.getElementById('toast');
  const hints = location.search.includes('hints');
  const byId = new Map(project.screens.map((s) => [s.id, s]));
  let current, history = [], down = null, lastTap = null, timer;

  const send = (msg) => { if (window.parent !== window) window.parent.postMessage({ source: 'screen-proto', ...msg }, '*'); };
  const ready = () => send({ type: 'ready', title: project.title, start: project.start,
    screens: project.screens.map(({ id, label }) => ({ id, label })) });

  function show(id) {
    current = byId.get(id);
    img.src = current.img;
    img.alt = current.label;
    toast.textContent = '';
    box.querySelectorAll('.hint').forEach((el) => el.remove());
    if (hints) for (const h of current.hotspots) {
      const el = document.createElement('div');
      el.className = 'hint';
      el.title = `${h.gesture} -> ${h.to || 'not captured'}`;
      Object.assign(el.style, { left: `${h.x * 100}%`, top: `${h.y * 100}%`, width: `${h.w * 100}%`, height: `${h.h * 100}%` });
      box.appendChild(el);
    }
    send({ type: 'screen', id });
  }

  function act(gesture, x, y) {
    const spot = hitTest(current, x, y, gesture);
    if (!spot && gesture !== 'tap') return;
    const kind = !spot ? 'miss' : spot.to === null ? 'uncaptured' : 'hit';
    send({ type: 'input', kind, screen: current.id, x, y, gesture, to: spot ? spot.to : null });
    if (kind === 'hit') { history.push(current.id); show(spot.to); }
    if (kind === 'uncaptured') {
      toast.textContent = 'This part is not in the test version';
      clearTimeout(timer);
      timer = setTimeout(() => { toast.textContent = ''; }, 2500);
    }
  }

  box.addEventListener('pointerdown', (e) => {
    if (!e.isPrimary) return;
    box.setPointerCapture(e.pointerId);
    down = { x: e.clientX, y: e.clientY };
  });
  box.addEventListener('pointercancel', () => { down = null; });
  box.addEventListener('pointerup', (e) => {
    if (!down || !e.isPrimary) return;
    const start = down; down = null;
    const gesture = classify(e.clientX - start.x, e.clientY - start.y);
    if (!gesture) return;
    if (gesture === 'tap') {
      if (repeated(lastTap, e.timeStamp)) return;
      lastTap = e.timeStamp;
    }
    const r = box.getBoundingClientRect();
    act(gesture, (start.x - r.left) / r.width, (start.y - r.top) / r.height); // where the finger landed
  });

  // desktop: mouse wheel and keys scroll like a swipe
  let lastWheel = null;
  const flick = (deltaY) => {
    const gesture = globalThis.ProtoCore.wheelGesture(deltaY, lastWheel, performance.now());
    if (!gesture) return false;
    lastWheel = performance.now();
    act(gesture, 0.5, 0.5);
    return true;
  };
  window.addEventListener('wheel', (e) => { e.preventDefault(); flick(e.deltaY); }, { passive: false });
  window.addEventListener('keydown', (e) => {
    const down = ['ArrowDown', 'PageDown', ' '].includes(e.key), up = ['ArrowUp', 'PageUp'].includes(e.key);
    if ((down || up) && !e.target.closest?.('input, textarea, select') && flick(down ? 100 : -100)) e.preventDefault();
  });

  window.addEventListener('message', (e) => {
    const m = e.data;
    if (e.source !== window.parent || !m || m.source !== 'screen-test') return;
    if (m.type === 'hello') ready();
    if (m.type === 'goto' && byId.has(m.screen)) { history = []; lastTap = null; show(m.screen); }
    if (m.type === 'back' && history.length) show(history.pop());
  });

  show(project.start);
  ready();
})();
