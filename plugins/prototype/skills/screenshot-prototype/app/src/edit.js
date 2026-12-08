// Pure editing helpers for the builder. Sets globalThis.ProtoEdit.
(function () {
  const { screenId } = globalThis.ProtoCore;
  const clamp = (v, max = 1) => Math.min(Math.max(v, 0), max);
  const round = (v) => Math.round(v * 10000) / 10000;

  const newProject = () => ({ format: 'screen-proto@1', title: 'My prototype', start: '', screens: [] });

  function nextId(screens, code) {
    const used = screens.filter((s) => s.id.startsWith(`${code}-`)).map((s) => Number(s.id.slice(code.length + 1)) || 0);
    return screenId(code, Math.max(0, ...used) + 1);
  }

  function labelFromName(name) {
    const text = name.replace(/\.[a-z0-9]+$/i, '').replace(/^\d+[-_ ]*/, '').replace(/[-_]+/g, ' ').trim() || name;
    return text[0].toUpperCase() + text.slice(1);
  }

  function rectFrom(a, b) {
    const x1 = clamp(Math.min(a.x, b.x)), y1 = clamp(Math.min(a.y, b.y));
    const x2 = clamp(Math.max(a.x, b.x)), y2 = clamp(Math.max(a.y, b.y));
    return { x: round(x1), y: round(y1), w: round(x2 - x1), h: round(y2 - y1) };
  }

  const moveRect = (r, dx, dy) => ({ ...r, x: round(clamp(r.x + dx, 1 - r.w)), y: round(clamp(r.y + dy, 1 - r.h)) });

  function addScreen(project, code, fileName, img) {
    const screen = { id: nextId(project.screens, code), label: labelFromName(fileName), img, hotspots: [] };
    project.screens.push(screen);
    if (!project.start) project.start = screen.id;
    return screen;
  }

  // Links to the removed screen are kept on purpose: validate() then names them.
  function removeScreen(project, id) {
    project.screens = project.screens.filter((s) => s.id !== id);
    if (project.start === id) project.start = project.screens[0]?.id || '';
  }

  globalThis.ProtoEdit = { newProject, nextId, labelFromName, rectFrom, moveRect, addScreen, removeScreen };
})();
