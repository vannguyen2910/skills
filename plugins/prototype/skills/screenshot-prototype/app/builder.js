// Builder page: add screenshots, draw hotspots, export one HTML file.
(async function () {
  const { validate } = window.ProtoCore;
  const { buildHtml, readHtml } = window.ProtoExport;
  const Edit = window.ProtoEdit;
  const $ = (id) => document.getElementById(id);
  let project = Edit.newProject(), screenId = '', spot = -1, drag = null, saveTimer;

  const screen = () => project.screens.find((s) => s.id === screenId);
  const say = (text) => { $('status').textContent = text; };

  // ---- autosave (IndexedDB: images are too big for localStorage) ----
  const db = await new Promise((resolve) => {
    const req = indexedDB.open('screen-prototype', 1);
    req.onupgradeneeded = () => req.result.createObjectStore('work');
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => resolve(null);
  });
  const store = (mode) => db.transaction('work', mode).objectStore('work');
  const load = () => new Promise((resolve) => {
    if (!db) return resolve(null);
    const req = store('readonly').get('project');
    req.onsuccess = () => resolve(req.result || null);
    req.onerror = () => resolve(null);
  });
  function writeNow() {
    clearTimeout(saveTimer);
    if (!db) return say('Not saved automatically in this browser. Export often.');
    const req = store('readwrite').put(project, 'project');
    req.onerror = () => say('Could not save automatically. Export now.');
  }
  const save = () => { clearTimeout(saveTimer); saveTimer = setTimeout(writeNow, 300); };

  // ---- drawing ----
  function el(tag, props = {}, ...children) {
    const node = Object.assign(document.createElement(tag), props);
    node.append(...children);
    return node;
  }
  const describe = (h) => `${h.gesture} → ${h.to === null ? 'not captured' : h.to}`;

  function renderSpots() {
    $('canvas').querySelectorAll('.spot').forEach((n) => n.remove());
    const s = screen();
    if (!s) return;
    s.hotspots.forEach((h, i) => {
      const box = el('div', { className: `spot${i === spot ? ' selected' : ''}`, textContent: describe(h) });
      Object.assign(box.style, { left: `${h.x * 100}%`, top: `${h.y * 100}%`, width: `${h.w * 100}%`, height: `${h.h * 100}%` });
      box.dataset.i = i;
      // whole-screen swipes are picked from the list, so they do not block drawing
      if (h.gesture !== 'tap' && h.w * h.h > 0.9) box.style.pointerEvents = 'none';
      $('canvas').append(box);
    });
  }

  function render() {
    const s = screen();
    if (document.activeElement !== $('title')) $('title').value = project.title;
    $('screens').replaceChildren(...project.screens.map((x) => {
      const b = el('button', { onclick: () => { screenId = x.id; spot = -1; render(); } },
        el('img', { src: x.img, alt: '' }), `${x.id} ${x.label}${x.id === project.start ? ' (start)' : ''}`);
      b.setAttribute('aria-current', x.id === screenId);
      return el('li', {}, b);
    }));
    $('empty').hidden = !!s;
    $('canvas').hidden = $('screenPanel').hidden = !s;
    $('spotPanel').hidden = !s || spot < 0;
    if (s) {
      if ($('shot').getAttribute('src') !== s.img) $('shot').src = s.img;
      $('screenId').textContent = s.id;
      if (document.activeElement !== $('label')) $('label').value = s.label;
      $('spots').replaceChildren(...s.hotspots.map((h, i) => {
        const b = el('button', { textContent: `${i + 1}. ${describe(h)}`, onclick: () => { spot = i; render(); } });
        b.setAttribute('aria-current', i === spot);
        return el('li', {}, b);
      }));
      const h = s.hotspots[spot];
      if (h) {
        $('gesture').value = h.gesture;
        const options = [new Option('Not captured', '')]
          .concat(project.screens.map((x) => new Option(`${x.id} ${x.label}`, x.id)));
        if (h.to && !project.screens.some((x) => x.id === h.to)) options.push(new Option(`${h.to} (missing)`, h.to));
        $('target').replaceChildren(...options);
        $('target').value = h.to || '';
      }
    }
    renderSpots();
    const errors = project.screens.length ? validate(project) : [];
    $('errors').replaceChildren(...(errors.length ? errors : ['None']).map((t) => el('li', { textContent: t })));
  }
  const changed = () => { save(); render(); };

  // ---- adding screens ----
  async function resized(file) {
    const bitmap = await createImageBitmap(file);
    const width = Math.min(780, bitmap.width);
    const canvas = el('canvas', { width, height: Math.round(bitmap.height * width / bitmap.width) });
    canvas.getContext('2d').drawImage(bitmap, 0, 0, canvas.width, canvas.height);
    return canvas.toDataURL('image/jpeg', 0.85);
  }
  async function addFiles(list) {
    const code = $('code').value.trim().replace(/[^A-Za-z0-9]/g, '') || 'J1';
    const files = [...list].sort((a, b) => a.name.localeCompare(b.name, undefined, { numeric: true }));
    const failed = [];
    for (const file of files) {
      try {
        const added = Edit.addScreen(project, code, file.name, await resized(file));
        screenId = screenId || added.id;
      } catch { failed.push(file.name); }
    }
    say(failed.length ? `Could not read: ${failed.join(', ')}` : `Added ${files.length} screens`);
    changed();
  }
  $('add').onchange = async (e) => { await addFiles(e.target.files); e.target.value = ''; };

  // ---- hotspots on the screenshot ----
  const point = (e) => {
    const r = $('canvas').getBoundingClientRect();
    return { x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.height };
  };
  $('canvas').onpointerdown = (e) => {
    const s = screen();
    if (!s || e.button !== 0) return;
    e.preventDefault();
    document.activeElement?.blur(); // so the Delete key acts on the hotspot, not a field
    $('canvas').setPointerCapture(e.pointerId);
    const hit = e.target.closest('.spot');
    if (hit) {
      spot = Number(hit.dataset.i);
      drag = { move: true, from: point(e), rect: { ...s.hotspots[spot] } };
    } else {
      spot = -1;
      drag = { move: false, from: point(e) };
    }
    render();
  };
  $('canvas').onpointermove = (e) => {
    if (!drag) return;
    const s = screen(), p = point(e);
    if (drag.move) {
      s.hotspots[spot] = Edit.moveRect(drag.rect, p.x - drag.from.x, p.y - drag.from.y);
    } else {
      const rect = Edit.rectFrom(drag.from, p);
      if (rect.w < 0.02 || rect.h < 0.01) return; // a click, not a drawing
      if (spot < 0) { s.hotspots.push({ ...rect, gesture: 'tap', to: null }); spot = s.hotspots.length - 1; }
      else Object.assign(s.hotspots[spot], rect);
    }
    renderSpots();
  };
  $('canvas').onpointerup = $('canvas').onpointercancel = () => { if (drag) { drag = null; changed(); } };

  // ---- panels ----
  $('title').oninput = (e) => { project.title = e.target.value; save(); };
  $('label').oninput = (e) => { screen().label = e.target.value; changed(); };
  $('start').onclick = () => { project.start = screenId; changed(); };
  const reorder = (step) => {
    const list = project.screens, i = list.indexOf(screen()), j = i + step;
    if (j < 0 || j >= list.length) return;
    [list[i], list[j]] = [list[j], list[i]];
    changed();
  };
  $('up').onclick = () => reorder(-1);
  $('down').onclick = () => reorder(1);
  $('swipe').onclick = () => {
    screen().hotspots.push({ x: 0, y: 0, w: 1, h: 1, gesture: 'swipe-up', to: null });
    spot = screen().hotspots.length - 1;
    changed();
  };
  $('remove').onclick = () => {
    if (!confirm(`Delete screen ${screenId} and its hotspots?`)) return;
    Edit.removeScreen(project, screenId);
    screenId = project.screens[0]?.id || ''; spot = -1;
    changed();
  };
  $('gesture').onchange = (e) => { screen().hotspots[spot].gesture = e.target.value; changed(); };
  $('target').onchange = (e) => { screen().hotspots[spot].to = e.target.value || null; changed(); };
  const removeSpot = () => { if (spot >= 0) { screen().hotspots.splice(spot, 1); spot = -1; changed(); } };
  $('removeSpot').onclick = removeSpot;
  addEventListener('keydown', (e) => {
    if ((e.key === 'Delete' || e.key === 'Backspace') && !e.target.closest('input, select')) removeSpot();
  });

  // ---- files ----
  async function build() {
    const text = async (url) => {
      const r = await fetch(url);
      if (!r.ok) throw new Error(`Cannot read ${url}`);
      return r.text();
    };
    return buildHtml(project, { core: await text('src/core.js'), runtime: await text('src/runtime.js') });
  }
  $('export').onclick = async () => {
    try {
      const url = URL.createObjectURL(new Blob([await build()], { type: 'text/html' }));
      el('a', { href: url, download: 'prototype.html' }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10000);
      say('Exported prototype.html');
    } catch (err) { say(`Not exported: ${err.message}`); }
  };
  $('preview').onclick = async () => {
    try { $('frame').srcdoc = await build(); $('previewBox').showModal(); }
    catch (err) { say(`No preview: ${err.message}`); }
  };
  $('closePreview').onclick = () => { $('previewBox').close(); };
  $('previewBox').onclose = () => { $('frame').srcdoc = ''; };
  async function openFile(file) {
    try {
      const opened = readHtml(await file.text());
      if (project.screens.length && !confirm('Replace the work on this page with the opened prototype?')) return;
      project = opened; screenId = project.screens[0]?.id || ''; spot = -1;
      say(`Opened ${file.name}`);
      changed();
    } catch (err) { say(err.message); }
  }
  $('open').onchange = async (e) => { if (e.target.files[0]) await openFile(e.target.files[0]); e.target.value = ''; };

  project = (await load()) || project;
  screenId = project.screens[0]?.id || '';
  render();
  addEventListener('pagehide', writeNow); // only after loading, so an empty page never overwrites saved work
  window.builder = { addFiles, openFile, build, project: () => project }; // for checks from the console
})();
