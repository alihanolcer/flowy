// Flowy translation helper. No dependencies, Node 18+.
// Lets an AI or a person translate only what is missing, without reading index.html.
//
//   node tools/l10n.mjs export          write lang/en.json (+ lang/tr.json) from L in index.html (the source for Weblate)
//   node tools/l10n.mjs status          how many texts each language has
//   node tools/l10n.mjs todo [codes]    small JSON of missing texts: {"key":"English text"} (one list for all languages,
//                                       or per language when codes are given: de,fr)
//   node tools/l10n.mjs merge file.json add translations: {"de":{"key":"…"},"fr":{…}}; checks {0} placeholders
//
// Only plain-text keys go to translators. Keys whose value is a function or a list stay in index.html.
import fs from 'fs';
import path from 'path';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const LANG = path.join(ROOT, 'lang');

function readL() {
  const s = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
  const i = s.indexOf('const L={');
  if (i < 0) throw new Error('const L={ not found in index.html');
  let d = 0, j = i + 8;
  for (; j < s.length; j++) {
    const c = s[j];
    if (c === "'" || c === '"' || c === '`') { const q = c; j++; while (s[j] !== q) { if (s[j] === '\\') j++; j++; } continue; }
    if (c === '{') d++; else if (c === '}') { d--; if (!d) break; }
  }
  const L = (0, eval)('(' + s.slice(i + 8, j + 1) + ')');
  const tr = {}, en = {};
  for (const [k, v] of Object.entries(L)) {
    if (!Array.isArray(v)) continue;
    if (typeof v[0] === 'string' && typeof v[1] === 'string') { tr[k] = v[0]; en[k] = v[1]; }
    else if (typeof v[0] === 'function' && typeof v[1] === 'function') {
      // texts built by a function: show them as a template with {0}, {1}, {2}, like the language files do
      try { const a = v[1]('{0}', '{1}', '{2}'), b = v[0]('{0}', '{1}', '{2}'); if (typeof a === 'string' && typeof b === 'string') { en[k] = a; tr[k] = b; }
        // the variant without a target (key + N), used when the second value is empty
        const an = v[1]('{0}', ''), bn = v[0]('{0}', ''); if (typeof an === 'string' && an !== a.replace('{1}', '')) { en[k + 'N'] = an; tr[k + 'N'] = bn; } } catch {}
    }
  }
  // texts that only the language files use
  en.lxNote = 'This translation is a draft and may contain mistakes. Missing parts appear in English.';
  tr.lxNote = 'Bu çeviri bir taslaktır ve hata içerebilir. Eksik kısımlar İngilizce görünür.';
  return { tr, en };
}
const langs = () => fs.readdirSync(LANG).filter(f => /^[a-z]{2,3}\.json$/.test(f) && !['en.json', 'tr.json'].includes(f)).map(f => f.slice(0, -5)).sort();
const load = c => { try { return JSON.parse(fs.readFileSync(path.join(LANG, c + '.json'), 'utf8')); } catch { return {}; } };
const write = (c, o) => fs.writeFileSync(path.join(LANG, c + '.json'), JSON.stringify(o, null, 1) + '\n');
const ph = s => (String(s).match(/\{\d\}/g) || []).sort().join('');

const [cmd = 'status', arg] = process.argv.slice(2);
const { tr, en } = readL();

if (cmd === 'export') {
  write('en', en); write('tr', tr);
  console.log(`lang/en.json and lang/tr.json: ${Object.keys(en).length} texts`);
} else if (cmd === 'status') {
  const n = Object.keys(en).length;
  console.log(`${n} texts to translate`);
  for (const c of langs()) { const o = load(c); const have = Object.keys(en).filter(k => o[k]).length; console.log(c.padEnd(4), String(have).padStart(4), `(${Math.round(100 * have / n)}%)`); }
} else if (cmd === 'todo') {
  const codes = arg ? arg.split(',') : null;
  if (!codes) {
    const miss = {};
    for (const k of Object.keys(en)) if (langs().some(c => !load(c)[k])) miss[k] = en[k];
    console.log(JSON.stringify(miss, null, 1));
  } else {
    const out = {};
    for (const c of codes) { const o = load(c); out[c] = Object.fromEntries(Object.keys(en).filter(k => !o[k]).map(k => [k, en[k]])); }
    console.log(JSON.stringify(out, null, 1));
  }
} else if (cmd === 'merge') {
  const inp = JSON.parse(fs.readFileSync(arg, 'utf8'));
  for (const [c, add] of Object.entries(inp)) {
    if (!/^[a-z]{2,3}$/.test(c) || c === 'en' || c === 'tr') { console.log('skip', c); continue; }
    const o = load(c); let n = 0;
    for (const [k, v] of Object.entries(add)) {
      if (!(k in en)) { console.log(c, 'unknown key', k); continue; }
      if (ph(v) !== ph(en[k])) { console.log(c, 'placeholder mismatch', k); continue; }
      o[k] = v; n++;
    }
    write(c, o); console.log(c, '+' + n);
  }
} else console.log('commands: export | status | todo [codes] | merge file.json');
