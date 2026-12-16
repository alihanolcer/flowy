"""Translation checks for every lang/<code>.json.
For each language (phone width): no element with data-l10n shows English when the language file has that key,
nothing is wider than the screen on Plan, Progress, Extras and Settings, theme names and descriptions come
from the file, and there are no console errors. Run like regression.py (see README.md)."""
import asyncio, json, os, glob
from h import H
F = lambda e: [x for x in e if '404' not in x and 'favicon' not in x]
ok = lambda c, m: print(('PASS ' if c else 'FAIL ') + m) or c
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CODES = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(ROOT, 'lang', '*.json')))
CHECK = """(lx)=>{const bad=[];
 for(const v of ['#v-plan','#v-duzen','#v-kayit','#v-ekstra','#v-ayar']){const r=document.querySelector(v);if(!r)continue;
  for(const e of r.querySelectorAll('[data-l10n]')){const k=e.dataset.l10n,x=lx[k];
   if(typeof x==='string'&&!x.includes('{')&&e.textContent.trim()!==x.trim())bad.push(k)}}
 return [...new Set(bad)]}"""
async def main():
    fails = 0
    h = await H().start(phone=True, clock=False); await h.act('ob-skip')
    for c in CODES:
        lx = json.load(open(os.path.join(ROOT, 'lang', c + '.json'), encoding='utf8'))
        h.errs.clear()
        await h.js("c=>{location.hash='#ayar';const s=document.querySelector('#lang');s.value=c;s.dispatchEvent(new Event('change',{bubbles:true}))}", c)
        await h.pg.wait_for_timeout(900)
        widths = {}
        for hs in ['#plan', '#kayit', '#ekstra', '#ayar']:
            await h.js(f"location.hash='{hs}'"); await h.pg.wait_for_timeout(300)
            widths[hs] = await h.js('document.documentElement.scrollWidth')
        bad = await h.js(CHECK, lx)
        await h.js("location.hash='#ayar'"); await h.pg.wait_for_timeout(200)
        sk = []
        for k in ['bilim', 'ruzgar', 'ejder']:
            sk.append(await h.js("k=>{const b=document.querySelector('#skins [data-skin='+k+']');b.click();return b.textContent.trim()}", k))
            await h.pg.wait_for_timeout(250)
            sk.append(await h.js("(document.querySelector('#skq')||{}).textContent||''"))
        dirOk = await h.js("document.documentElement.dir") == ('rtl' if c in ('ar', 'fa', 'he', 'ckb') else 'ltr')
        good = (not bad and all(w <= 390 for w in widths.values()) and sk[0] == lx['sk_bilim'] and lx['skD_bilim'] in sk[1] and sk[2] == lx['sk_ruzgar'] and lx['skD_ruzgar'] in sk[3] and lx['ejderQ'] in sk[5]
                and dirOk and not F(h.errs))
        fails += not ok(good, f"{c}: english={bad[:6]} widths={set(widths.values())} dir={dirOk} errors={F(h.errs)[:2]} themes={'ok' if sk[0]==lx['sk_bilim'] and lx['ejderQ'] in sk[5] else sk}")
    await h.close()
    print(f'{len(CODES) - fails}/{len(CODES)} languages passed')
asyncio.run(main())
