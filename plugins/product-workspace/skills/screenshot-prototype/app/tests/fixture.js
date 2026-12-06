// node tests/fixture.js -> writes a two-screen prototype and a message-logging host page into the given folder
const fs = require('node:fs');
require('../src/core.js'); require('../src/export.js');
const out = process.argv[2];
const svg = (t, c) => 'data:image/svg+xml;base64,' + Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="780" height="1690"><rect width="780" height="1690" fill="${c}"/><rect x="78" y="169" width="312" height="169" fill="#333"/><text x="40" y="900" font-size="80">${t}</text></svg>`).toString('base64');
const project = { format: 'screen-proto@1', title: 'Fixture', start: 'J1-01', screens: [
  { id: 'J1-01', label: 'one', img: svg('ONE', '#cde'), hotspots: [
    { x: 0.1, y: 0.1, w: 0.4, h: 0.1, gesture: 'tap', to: 'J1-02' },
    { x: 0.6, y: 0.1, w: 0.3, h: 0.1, gesture: 'tap', to: null },
    { x: 0, y: 0.5, w: 1, h: 0.5, gesture: 'swipe-up', to: 'J1-02' }] },
  { id: 'J1-02', label: 'two', img: svg('TWO', '#edc'), hotspots: [] }] };
fs.writeFileSync(`${out}/proto.html`, globalThis.ProtoExport.buildHtml(project, { core: fs.readFileSync('src/core.js', 'utf8'), runtime: fs.readFileSync('src/runtime.js', 'utf8') }));
fs.writeFileSync(`${out}/host.html`, `<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><body style="margin:0"><iframe id="f" src="proto.html?hints" style="width:100vw;height:100vh;border:0"></iframe><script>window.log=[];addEventListener('message',e=>log.push(e.data))</script>`);
