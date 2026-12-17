// Keeps the Content-Security-Policy in index.html in step with its inline script.
// The policy allows only the script whose SHA-256 hash it lists, so a script that
// gets injected into the page (for example through a malicious backup) does not run.
//
//   node tools/csp.mjs          update the hash after editing index.html
//   node tools/csp.mjs --check  exit 1 if the hash is out of date (used by the tests)
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const file = process.argv.find(a => a.endsWith('.html')) || 'index.html';
const check = process.argv.includes('--check');
const html = readFileSync(file, 'utf8');

const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
if (scripts.length === 0) { console.error('No inline <script> found.'); process.exit(1); }
const hashes = scripts.map(s => `'sha256-${createHash('sha256').update(s, 'utf8').digest('base64')}'`);
const want = `script-src 'self' ${hashes.join(' ')};`;

const re = /script-src [^;]*;/;
const meta = /<meta http-equiv="Content-Security-Policy" content="[^"]*">/.exec(html);
if (!meta || !re.test(meta[0])) { console.error('No CSP meta tag with script-src found.'); process.exit(1); }
const have = re.exec(meta[0])[0];

if (have === want) { console.log('CSP hash is up to date.'); process.exit(0); }
if (check) {
  console.error('CSP hash is out of date. Run: node tools/csp.mjs');
  process.exit(1);
}
writeFileSync(file, html.replace(meta[0], meta[0].replace(re, want)));
console.log('CSP updated:', want);
