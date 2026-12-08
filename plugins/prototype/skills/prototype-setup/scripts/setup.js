// node setup.js <folder> — copies assets/ into the folder. Existing files are never overwritten.
const fs = require('fs'), path = require('path');
const target = process.argv[2];
if (!target) { console.error('usage: node setup.js <folder>'); process.exit(1); }
const from = path.join(__dirname, '..', 'assets');
(function copy(rel) {
  fs.mkdirSync(path.join(target, rel), { recursive: true });
  for (const e of fs.readdirSync(path.join(from, rel), { withFileTypes: true })) {
    const file = path.join(rel, e.name), to = path.join(target, file);
    if (e.isDirectory()) copy(file);
    else if (fs.existsSync(to)) console.log('kept   ' + file);
    else { fs.copyFileSync(path.join(from, file), to); console.log('added  ' + file); }
  }
})('');
