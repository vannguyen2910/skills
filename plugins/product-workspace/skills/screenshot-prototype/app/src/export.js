// Builds and reads the single-file prototype. Classic script: sets globalThis.ProtoExport.
(function () {
  const FORMAT = 'screen-proto@1';
  const CSS = 'html,body{margin:0;height:100%;background:#111;overflow:hidden;font-family:system-ui,sans-serif}' +
    '#stage{height:100%;display:flex;align-items:center;justify-content:center}' +
    '#screen{position:relative;line-height:0;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}' +
    '#screen img{display:block;max-width:100vw;max-height:100vh;max-height:100dvh;pointer-events:none}' +
    '.hint{position:absolute;border:2px solid #e0007a;background:rgba(224,0,122,.15);box-sizing:border-box}' +
    '#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#fff;color:#111;padding:10px 16px;border-radius:8px;font-size:15px;line-height:1.3;width:max-content;max-width:80vw;text-align:center;box-shadow:0 2px 12px rgba(0,0,0,.4)}' +
    '#toast:empty{display:none}';

  const escapeText = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

  function buildHtml(project, { core, runtime }) {
    const errors = globalThis.ProtoCore.validate(project);
    if (errors.length) throw new Error(errors.join('; '));
    const data = JSON.stringify(project).replace(/</g, '\\u003c'); // keeps "</script>" in labels harmless
    return `<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<title>${escapeText(project.title)}</title><style>${CSS}</style></head>
<body><main id="stage"><div id="screen"><img alt=""></div></main><div id="toast" role="status"></div>
<script type="application/json" id="proto-data">${data}</script>
<script>${core}</script>
<script>${runtime}</script>
</body></html>
`;
  }

  function readHtml(html) {
    const m = html.match(/<script type="application\/json" id="proto-data">([\s\S]*?)<\/script>/);
    const project = m && JSON.parse(m[1]);
    if (!project || project.format !== FORMAT) throw new Error('This is not a prototype made by this builder');
    return project;
  }

  globalThis.ProtoExport = { FORMAT, buildHtml, readHtml };
})();
