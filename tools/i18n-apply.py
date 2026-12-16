"""Add translations to lang/<code>.json.
Usage: python3 tools/i18n-apply.py GROUP.py  (lines 'key = value')  or  tools/i18n-apply.py KEYS.json GROUP.py
KEYS.json: list of keys. GROUP.py: T = {code: '''one value per line, in KEYS order'''}.
A value that is a [title, text] pair in L is written as 'title || text'.
Existing keys are never overwritten. Placeholder count must match English.
First write L to a file: node tools/i18n-missing.mjs --dump /tmp/flowy-L.json (or set LJSON).
Run from the repo root (or set FLOWY to it)."""
import json, sys, os, importlib.util
ROOT = os.environ.get('FLOWY', os.getcwd())
# Two forms: apply.py KEYS.json GROUP.py (values in KEYS order), or apply.py GROUP.py with 'key = value' lines.
KV = len(sys.argv) == 2
KEYS = None if KV else json.load(open(sys.argv[1]))
spec = importlib.util.spec_from_file_location('g', sys.argv[-1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
L = json.load(open(os.environ.get('LJSON', '/tmp/flowy-L.json')))
for lang, vals in g.T.items():
    lines = [v.strip() for v in vals.strip().split('\n') if v.strip()]
    if KV:
        pairs = [tuple(x.strip() for x in v.split(' = ', 1)) for v in lines]
        bad = [p[0] for p in pairs if len(p) != 2 or p[0] not in L]
        assert not bad, (lang, bad[:5])
        keys, vals = [p[0] for p in pairs], [p[1] for p in pairs]
        assert len(set(keys)) == len(keys), (lang, 'duplicate keys')
    else:
        keys, vals = KEYS, lines
        assert len(vals) == len(KEYS), (lang, len(vals), len(KEYS))
    p = os.path.join(ROOT, 'lang', lang + '.json')
    j = json.loads(open(p, encoding='utf8').read())
    for k, v in zip(keys, vals):
        en = L[k][1]
        if isinstance(en, list) and v.startswith('['):
            v = json.loads(v)  # a list may also be given as JSON (needed for nested lists such as resX)
            assert json.dumps(v).count('{') == json.dumps(en).count('{') and len(v) == len(en), (lang, k)
        elif isinstance(en, list) and all(isinstance(x, str) for x in en):
            v = [x.strip() for x in v.split('||')]; assert len(v) == len(en), (lang, k)
            assert all(a.count('{') == b.count('{') for a, b in zip(v, en)), (lang, k)
        elif isinstance(en, list):
            v = json.loads(v)  # nested lists (res, resX) are given as JSON
            assert json.dumps(v).count('{') == json.dumps(en).count('{') and len(v) == len(en), (lang, k)
        else:
            assert v.count('{') == en.count('{'), (lang, k, v)
        if isinstance(v, str) and en.endswith(" ") and not v.endswith(" "): v += " "
        if isinstance(v, str) and en.startswith(" ") and not v.startswith(" "): v = " " + v
        if k not in j: j[k] = v
    open(p, 'w', encoding='utf8').write(json.dumps(j, ensure_ascii=False))
    print(lang, len(j))
