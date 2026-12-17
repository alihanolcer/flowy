// Makes a new Flowy version in one step. No dependencies, Node 18+.
//
//   node tools/release.mjs 2026.12.18a "Türkçe not" "English note"
//
// Sets APP_VER in index.html, writes version.json (shown in the update bar),
// updates the CSP hash, regenerates lang/en.json and saves versions/<version>.html.
// Then add the entry to CHANGELOG.md, run node tools/check.mjs, commit and push.
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';
import { fileURLToPath } from 'url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [ver, tr, en] = process.argv.slice(2);
if (!/^\d{4}\.\d{2}\.\d{2}[a-z]*$/.test(ver || '') || !tr || !en) {
  console.error('Usage: node tools/release.mjs 2026.12.18a "Türkçe not" "English note"');
  process.exit(1);
}
const f = path.join(ROOT, 'index.html');
let html = fs.readFileSync(f, 'utf8');
if (!/const APP_VER='[^']+'/.test(html)) { console.error('APP_VER not found in index.html'); process.exit(1); }
html = html.replace(/const APP_VER='[^']+'/, `const APP_VER='${ver}'`);
fs.writeFileSync(f, html);
const run = (...a) => execFileSync('node', a.map((x, i) => i === 0 ? path.join(ROOT, x) : x), { stdio: 'inherit' });
run('tools/csp.mjs');
run('tools/l10n.mjs', 'export');
fs.writeFileSync(path.join(ROOT, 'version.json'), JSON.stringify({ v: ver, notes: { tr, en } }));
fs.copyFileSync(f, path.join(ROOT, 'versions', ver + '.html'));
console.log(`Version ${ver} is ready. Add it to CHANGELOG.md, run node tools/check.mjs, then commit and push.`);
