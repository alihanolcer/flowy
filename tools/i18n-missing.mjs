// Which texts are missing in lang/<code>.json?
//   node tools/i18n-missing.mjs                 counts per language + keys missing everywhere
//   node tools/i18n-missing.mjs --lang de       missing keys for one language with their English text
//   node tools/i18n-missing.mjs --dump FILE     write L (Turkish + English) as JSON for tools/i18n-apply.py
// Functions in L are written with {0}, {1}, ... placeholders, as the language files expect.
import fs from 'node:fs';
import path from 'node:path';
const root = path.join(path.dirname(new URL(import.meta.url).pathname), '..');
const src = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const i = src.indexOf('const L={'); let d = 0, j = i + 8;
for (; j < src.length; j++) {
  const c = src[j];
  if (c === "'" || c === '"' || c === '`') { const q = c; j++; while (src[j] !== q) { if (src[j] === '\\') j++; j++ } continue }
  if (c === '{') d++; else if (c === '}') { d--; if (d === 0) break }
}
const raw = eval('(' + src.slice(i + 8, j + 1) + ')');
const L = {};
for (const [k, v] of Object.entries(raw)) L[k] = v.map(x => typeof x === 'function' ? x('{0}', '{1}', '{2}', '{3}', '{4}') : x);
const a = process.argv.slice(2), opt = n => { const p = a.indexOf(n); return p < 0 ? null : a[p + 1] };
if (opt('--dump')) { fs.writeFileSync(opt('--dump'), JSON.stringify(L)); console.log('wrote', Object.keys(L).length, 'keys') }
const langs = fs.readdirSync(path.join(root, 'lang')).filter(f => f.endsWith('.json')).map(f => f.slice(0, -5)).sort();
const miss = {};
for (const c of langs) { const x = JSON.parse(fs.readFileSync(path.join(root, 'lang', c + '.json'), 'utf8')); miss[c] = Object.keys(L).filter(k => !(k in x)) }
if (opt('--lang')) { for (const k of miss[opt('--lang')]) console.log(k, '=', JSON.stringify(L[k][1])) }
else if (!opt('--dump')) {
  console.log(Object.keys(L).length + ' keys in L');
  console.log(langs.map(c => c + ':' + miss[c].length).join(' '));
  const all = Object.keys(L).filter(k => langs.every(c => miss[c].includes(k)));
  console.log(all.length + ' keys missing in every language (English shows instead)');
}
