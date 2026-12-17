// Quick checks before a commit or a release. No dependencies, Node 18+.
//
//   node tools/check.mjs            run every check; exits 1 if one fails
//
// Checks: the inline script parses; every text in L has Turkish and English;
// no key is written twice in L (the second silently wins); the CSP hash matches;
// APP_VER, version.json and versions/<version>.html agree; no inline event
// handlers or javascript: links (the CSP would block them).
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';
import { fileURLToPath } from 'url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
let bad = 0;
const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) bad++; };

// 1. the inline script parses
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
for (const [i, s] of scripts.entries()) {
  try { new Function(s); ok(true, `script ${i + 1} parses`); } catch (e) { ok(false, `script ${i + 1}: ${e.message}`); }
}

// 2. the text table: pairs and duplicate keys
const i0 = html.indexOf('const L={');
let d = 0, j = i0 + 8;
for (; j < html.length; j++) {
  const c = html[j];
  if (c === "'" || c === '"' || c === '`') { const q = c; j++; while (html[j] !== q) { if (html[j] === '\\') j++; j++; } continue; }
  if (c === '{') d++; else if (c === '}') { d--; if (!d) break; }
}
const src = html.slice(i0 + 8, j + 1);
const L = (0, eval)('(' + src + ')');
const unpaired = Object.entries(L).filter(([, v]) => Array.isArray(v) && (v.length < 2 || v[0] == null || v[1] == null || v[0] === '' && v[1] !== '')).map(([k]) => k);
ok(!unpaired.length, `every text has Turkish and English${unpaired.length ? ': ' + unpaired.join(', ') : ''}`);
// top-level keys only: walk the source and record keys at depth 1
const keys = [];
{ let dep = 0, tok = '';
  for (let k = 0; k < src.length; k++) {
    const c = src[k];
    if (c === "'" || c === '"' || c === '`') { const q = c; k++; while (src[k] !== q) { if (src[k] === '\\') k++; k++; } tok = ''; continue; }
    if (c === '{' || c === '[' || c === '(') { dep++; tok = ''; continue; }
    if (c === '}' || c === ']' || c === ')') { dep--; tok = ''; continue; }
    if (dep === 1 && c === ':' && /^[A-Za-z_$][\w$]*$/.test(tok.trim())) keys.push(tok.trim());
    tok = /[\w$\s]/.test(c) ? (c === '\n' ? '' : tok + c) : '';
  }
}
const seen = new Set(), dup = new Set();
for (const k of keys) { if (seen.has(k)) dup.add(k); seen.add(k); }
ok(!dup.size, `no text key written twice${dup.size ? ': ' + [...dup].join(', ') : ''}`);

// 3. CSP hash
try { execFileSync('node', [path.join(ROOT, 'tools/csp.mjs'), '--check'], { stdio: 'pipe' }); ok(true, 'CSP hash matches the script'); }
catch { ok(false, 'CSP hash is out of date: run node tools/csp.mjs'); }

// 4. no inline handlers or javascript: links (they would be blocked)
const inl = html.match(/\son(click|error|load|change|input|submit|key\w+|mouse\w+|focus|blur)\s*=\s*["'`]/gi) || [];
ok(!inl.length && !/href\s*=\s*["'`]javascript:/i.test(html), 'no inline event handlers or javascript: links');

// 5. language files: plain text only, no < or > that the English text doesn't have
{ const en = JSON.parse(fs.readFileSync(path.join(ROOT, 'lang', 'en.json'), 'utf8')); const probs = [];
  for (const f of fs.readdirSync(path.join(ROOT, 'lang')).filter(x => /^[a-z]{2,3}\.json$/.test(x))) {
    let d; try { d = JSON.parse(fs.readFileSync(path.join(ROOT, 'lang', f), 'utf8')); } catch (e) { probs.push(f + ': not valid JSON'); continue; }
    for (const [k, v] of Object.entries(d)) {
      if (typeof v !== 'string') probs.push(`${f} ${k}: not text`);
      else if (/[<>]/.test(v) && !/[<>]/.test(String(en[k] || ''))) probs.push(`${f} ${k}: has < or >`);
    }
  }
  ok(!probs.length, `language files hold plain text only${probs.length ? ': ' + probs.slice(0, 5).join('; ') : ''}`); }

// 6. versions agree
const appVer = (/const APP_VER='([^']+)'/.exec(html) || [])[1];
const v = JSON.parse(fs.readFileSync(path.join(ROOT, 'version.json'), 'utf8')).v;
ok(appVer === v, `APP_VER (${appVer}) matches version.json (${v})`);
ok(fs.existsSync(path.join(ROOT, 'versions', v + '.html')), `versions/${v}.html exists`);

console.log(bad ? `\n${bad} check(s) failed.` : '\nAll checks passed.');
process.exit(bad ? 1 : 0);
