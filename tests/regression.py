import asyncio,json,os
from h import H
AXE=open(os.environ.get('AXE','node_modules/axe-core/axe.min.js')).read()
F=lambda e:[x for x in e if '404' not in x and 'favicon' not in x]
ok=lambda c,m: print(('PASS ' if c else 'FAIL ')+m)
async def axe(h):
    await h.pg.add_script_tag(content=AXE)
    return await h.js("""async()=>{scrollTo(0,0);await new Promise(r=>setTimeout(r,50));const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}});return r.violations.map(v=>v.id+':'+v.nodes.length)}""")
async def main():
    # onboarding
    h=await H().start(phone=True)
    lab=await h.js("document.querySelector('#onb').getAttribute('aria-labelledby')+'|'+(document.querySelector('#onbh')||{}).textContent")
    ok(lab.startswith('onbh|') and len(lab)>6, 'onboarding labelled: '+lab)
    dots=[]
    for i in range(8):
        dots.append(await h.js("document.querySelectorAll('#onbbox .dots i').length"))
        await h.js("(()=>{const o=document.querySelector('[data-act=ob-tip][data-v=\"1\"]');if(o)o.click()})()"); await h.pg.wait_for_timeout(100)
        await h.js("[...document.querySelectorAll('#onbbox button.pri')].pop().click()"); await h.pg.wait_for_timeout(200)
    ok(dots==[8]*8 and await h.js("document.querySelector('#onb').hidden"),'guide: 8 steps, then closes '+str(dots))
    # core flow
    await h.act('start'); await h.ff(10*60000); await h.act('pause'); await h.ff(3*60000); await h.act('resume'); await h.ff(30*60000)
    await h.pg.reload(); await h.pg.wait_for_timeout(500)
    await h.act('stop'); st=await h.S()
    ok(abs(st['sessions'][-1]['focus']-40*60000)<3000,'focus 40 min after pause+reload')
    ok('8' in await h.js("document.querySelector('#bm').textContent"),'break 8 min')
    await h.act('brkstart'); await h.ff(9*60000)
    ok('Mola bitti' in await h.js("document.body.innerText"),'break end banner')
    for hs in ['#simdi','#plan','#kayit','#ekstra','#ayar']:
        await h.js(f"location.hash='{hs}'"); await h.pg.wait_for_timeout(400)
        sw=await h.js('document.documentElement.scrollWidth')
        v=await axe(h); ok(sw==390 and not v, f'{hs} phone: width {sw}, axe {v}')
    ok(not F(h.errs),'no console errors '+str(F(h.errs)))
    await h.close()
    # desktop dark axe
    h=await H().start(phone=False,color='dark',clock=False); await h.act('ob-skip')
    for hs in ['#simdi','#plan','#kayit','#ekstra','#ayar']:
        await h.js(f"location.hash='{hs}'"); await h.pg.wait_for_timeout(400)
        v=await axe(h); ok(not v, f'{hs} desktop dark axe {v}')
    # two tabs
    A=h.pg; B=await h.ctx.new_page(); await B.goto(A.url); await B.wait_for_timeout(700)
    await A.bring_to_front(); await A.evaluate("location.hash='#simdi'"); await A.wait_for_timeout(300)
    await A.evaluate("document.querySelector('[data-act=start]').click()"); await A.wait_for_timeout(800)
    await B.bring_to_front(); await B.evaluate("location.hash='#simdi'"); await B.wait_for_timeout(300)
    await B.evaluate("(()=>{const b=[...document.querySelectorAll('#v-simdi button')].filter(b=>b.innerText.trim()==='+5');b[0].click()})()"); await B.wait_for_timeout(800)
    await A.reload(); await A.wait_for_timeout(700)
    s=await A.evaluate("JSON.parse(localStorage.getItem('akis.v1'))")
    ok(bool(s['run']) and any(x.get('adj') for x in s['sessions']),'two tabs: run and +5 both kept')
    # backup filename
    await A.evaluate("location.hash='#ayar'"); await A.wait_for_timeout(300)
    async with A.expect_download() as dl: await A.evaluate("document.querySelector('[data-act=json]').click()")
    ok((await dl.value).suggested_filename.startswith('flowy-yedek-'),'backup name '+(await dl.value).suggested_filename)
    ok(not F(h.errs),'no console errors '+str(F(h.errs)))
    await h.close()
    # long name
    # the real Content-Security-Policy must let the app's own script run (the other checks bypass it to inject axe)
    c=await H().start(phone=True,clock=False,csp=True)
    ok(await c.js("document.querySelectorAll('#onbbox button').length")>0 and not [e for e in c.errs if 'Content Security Policy' in e],'app runs under its CSP '+str([e[:80] for e in c.errs if 'Content Security' in e]))
    await c.close()
    h=await H().start(phone=True,clock=False); await h.act('ob-skip')
    await h.js("(()=>{const S=JSON.parse(localStorage.getItem('akis.v1'));S.tasks[0].name='Moleküler Biyoloji ve Genetik Yüksek Lisans Tezi Literatür Taraması';localStorage.setItem('akis.v1',JSON.stringify(S))})()")
    await h.pg.reload(); await h.pg.wait_for_timeout(500)
    await h.js("const s=document.querySelector('#task');s.value=JSON.parse(localStorage.getItem('akis.v1')).tasks[0].id;s.dispatchEvent(new Event('change',{bubbles:true}))")
    w=await h.js("Math.round(document.querySelector('#task').getBoundingClientRect().right)")
    ok(w<=390,'long name select right edge '+str(w))
    await h.close()
asyncio.run(main())
