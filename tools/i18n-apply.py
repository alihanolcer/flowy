"""Add translations to lang/<code>.json.
Usage: python3 apply.py KEYS.json GROUP.py
KEYS.json: list of keys. GROUP.py: T = {code: '''one value per line, in KEYS order'''}.
A value that is a [title, text] pair in L is written as 'title || text'.
Existing keys are never overwritten. Placeholder count must match English.
First write L to a file: node tools/i18n-missing.mjs --dump /tmp/flowy-L.json (or set LJSON).
Run from the repo root (or set FLOWY to it)."""
import json, sys, os, importlib.util
ROOT = os.environ.get('FLOWY', os.getcwd())
KEYS = json.load(open(sys.argv[1]))
spec = importlib.util.spec_from_file_location('g', sys.argv[2]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
L = json.load(open(os.environ.get('LJSON', '/tmp/flowy-L.json')))
for lang, vals in g.T.items():
    vals = [v.strip() for v in vals.strip().split('\n') if v.strip()]
    assert len(vals) == len(KEYS), (lang, len(vals), len(KEYS))
    p = os.path.join(ROOT, 'lang', lang + '.json')
    j = json.loads(open(p, encoding='utf8').read())
    for k, v in zip(KEYS, vals):
        en = L[k][1]
        if isinstance(en, list):
            v = [x.strip() for x in v.split('||')]; assert len(v) == len(en), (lang, k)
            assert all(a.count('{') == b.count('{') for a, b in zip(v, en)), (lang, k)
        else:
            assert v.count('{') == en.count('{'), (lang, k, v)
        if isinstance(v, str) and en.endswith(" ") and not v.endswith(" "): v += " "
        if k not in j: j[k] = v
    open(p, 'w', encoding='utf8').write(json.dumps(j, ensure_ascii=False))
    print(lang, len(j))
