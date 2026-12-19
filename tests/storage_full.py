# Storage full: changes go to the daily IndexedDB copy, a message shows once, and the next start takes them back.
# Also checks that two tabs still keep each other's changes with the cheaper akis.w check.
import os
from playwright.sync_api import sync_playwright
URL=os.environ.get('FURL','http://localhost:8765/index.html')
fails=0
def ok(c,m):
    global fails
    print(('PASS ' if c else 'FAIL ')+m)
    if not c: fails+=1
LS="()=>JSON.parse(localStorage.getItem('akis.v1')).parked.map(p=>p.text)"
def park(pg,txt):
    pg.evaluate("()=>location.hash='simdi'");pg.wait_for_timeout(300)
    pg.fill('#parkin',txt);pg.evaluate("()=>document.querySelector('[data-act=park]').click()");pg.wait_for_timeout(500)
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}),args=['--no-sandbox'])
    c=b.new_context();pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(URL);pg.wait_for_timeout(800);pg.evaluate("()=>{localStorage.setItem('akis.v1',JSON.stringify(Object.assign(JSON.parse(localStorage.getItem('akis.v1')),{})));localStorage.removeItem('flowy.obOpen')}");pg.reload();pg.wait_for_timeout(1200)
    pg.evaluate("()=>{const o=document.querySelector('#onb');if(!o.hidden){const x=[...o.querySelectorAll('button')].find(b=>/Geç|Skip/.test(b.textContent));x&&x.click()};o.hidden=true}")
    park(pg,'once')
    pg.evaluate("""()=>{const o=Storage.prototype.setItem;window.__o=o;Storage.prototype.setItem=function(k,v){if(k==='akis.v1')throw new DOMException('full','QuotaExceededError');return o.call(this,k,v)}}""")
    park(pg,'during-full-1')
    vis=pg.evaluate("()=>!document.querySelector('#banner').hidden&&document.querySelector('#banner b').textContent")
    ok(bool(vis),'storage-full message shown: %s'%vis)
    pg.wait_for_timeout(5500);park(pg,'during-full-2');pg.wait_for_timeout(1500)
    ok('during-full-2' not in pg.evaluate(LS),'localStorage really stale')
    pg.evaluate("()=>{Storage.prototype.setItem=window.__o}")
    pg.reload();pg.wait_for_timeout(2500)
    ls=pg.evaluate(LS)
    ok('during-full-1' in ls and 'during-full-2' in ls,'after reload both notes are back from the daily copy %s'%ls)
    shown=pg.evaluate("()=>document.querySelector('#v-simdi').innerText")
    ok('during-full-2' in shown,'and visible on screen')
    ok(not errs,'no page errors %s'%errs)
    # two tabs
    p2=c.new_page();p2.goto(URL);p2.wait_for_timeout(1500)
    pg.bring_to_front();pg.evaluate("()=>{location.hash='simdi';document.querySelector('[data-act=start]').click()}");pg.wait_for_timeout(800)
    p2.bring_to_front();park(p2,'from-tab2')
    pg.bring_to_front();park(pg,'from-tab1');pg.reload();pg.wait_for_timeout(1500)
    s=pg.evaluate("()=>{const d=JSON.parse(localStorage.getItem('akis.v1'));return [!!d.run,d.parked.map(p=>p.text)]}")
    ok(s[0] and 'from-tab2' in s[1] and 'from-tab1' in s[1],'two tabs: running block and both notes kept %s'%s)
    ok(pg.evaluate("()=>localStorage.getItem('akis.w')")==str(pg.evaluate("()=>JSON.parse(localStorage.getItem('akis.v1')).wAt")),'akis.w matches wAt')
    b.close()
raise SystemExit(1 if fails else 0)
