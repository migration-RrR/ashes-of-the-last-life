// Сборка: node tools/build.js
//  dist/index.html — вся игра ОДНИМ файлом (для GitHub Pages / отправки другу)
//  www/            — копия для упаковки в Android-приложение (Capacitor)
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const rd = f => fs.readFileSync(path.join(root, f), 'utf8');
let html = rd('index.html');
html = html.replace(/<link rel="stylesheet" href="([^"]+)">/g, (m, f) => '<style>' + rd(f) + '</style>');
html = html.replace(/<script src="([^"]+)"><\/script>/g, (m, f) => '<script>' + rd(f) + '</script>');
fs.mkdirSync(path.join(root, 'dist'), { recursive: true });
fs.writeFileSync(path.join(root, 'dist', 'index.html'), html);
fs.rmSync(path.join(root, 'www'), { recursive: true, force: true });
fs.mkdirSync(path.join(root, 'www'), { recursive: true });
['index.html', 'css', 'js'].forEach(f => fs.cpSync(path.join(root, f), path.join(root, 'www', f), { recursive: true }));
console.log('OK: dist/index.html (' + Math.round(html.length / 1024) + ' KB) и www/');
