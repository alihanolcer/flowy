# Update of the offline copy: a download that fails halfway keeps the old, working copy;
# a normal update works and the page still opens offline afterwards.
import os
from playwright.sync_api import sync_playwright
URL=os.environ.get('FURL','http://localhost:8765/index.html')
fails=0
def ok(c,m):
    global fails
    print(('PASS ' if c else 'FAIL ')+m)
    if not c: fails+=1
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}),args=['--no-sandbox'])
    c=b.new_context();pg=c.new_page()
    pg.goto(URL);pg.wait_for_timeout(800);pg.evaluate("async()=>{await navigator.serviceWorker.register('sw.js');await navigator.serviceWorker.ready}");pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(1500)
    keys=lambda:pg.evaluate("async()=>{const c=await caches.open('flowy-app');return (await c.keys()).map(r=>new URL(r.url).pathname)}")
    k0=keys();ok(len(k0)>=6,'cache filled %s'%k0)
    c.route('**/icon-512.png',lambda r:r.abort())
    res=pg.evaluate("async()=>{const reg=await navigator.serviceWorker.ready;return await new Promise(res=>{const ch=new MessageChannel();ch.port1.onmessage=e=>res(e.data);reg.active.postMessage('update',[ch.port2]);setTimeout(()=>res('timeout'),8000)})}")
    k1=keys();ok(res=='failed' and len(k1)==len(k0),'failed download keeps the old cache (%s, %d files)'%(res,len(k1)))
    c.unroute('**/icon-512.png')
    res=pg.evaluate("async()=>{const reg=await navigator.serviceWorker.ready;return await new Promise(res=>{const ch=new MessageChannel();ch.port1.onmessage=e=>res(e.data);reg.active.postMessage('update',[ch.port2]);setTimeout(()=>res('timeout'),8000)})}")
    ok(res=='done' and len(keys())==6,'normal update works (%s)'%res)
    c.set_offline(True);pg.reload();pg.wait_for_timeout(1500)
    ok(pg.evaluate("()=>!!document.querySelector('#v-simdi')"),'opens offline after update')
    b.close()
raise SystemExit(1 if fails else 0)
