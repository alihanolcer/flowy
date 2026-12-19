# Plan → tasks, a course: class time is entered in minutes day by day, always editable,
# the weekly total updates while typing and focus stays in the field; old weekly-hours data still counts.
import os,json
from playwright.sync_api import sync_playwright
URL=os.environ.get('FURL','http://localhost:8765/index.html')
fails=0
def ok(c,m):
    global fails
    print(('PASS ' if c else 'FAIL ')+m)
    if not c: fails+=1
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}),args=['--no-sandbox'])
    pg=b.new_context(locale='tr-TR').new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(URL);pg.wait_for_timeout(800)
    st=json.loads(pg.evaluate("localStorage.getItem('akis.v1')"))
    st['tasks'][0].update({'course':True,'ects':6,'cls':{'1':90}});st['tasks'][1].update({'course':True,'ects':4,'clsW':3})
    pg.evaluate("t=>{localStorage.setItem('akis.v1',t);localStorage.removeItem('flowy.obOpen')}",json.dumps(st));pg.reload();pg.wait_for_timeout(1200)
    pg.evaluate("()=>{const o=document.querySelector('#onb');if(o)o.hidden=true;location.hash='gorev'}");pg.wait_for_timeout(600)
    i0=st['tasks'][0]['id'];i1=st['tasks'][1]['id']
    ok(pg.locator('[data-cw]').count()==0,'no weekly-hours box any more')
    f=pg.locator(f'[data-cc="{i0}:2"]');f.scroll_into_view_if_needed()
    ok(f.is_visible() and f.is_enabled(),'day boxes visible and editable even when another day is filled')
    f.click();f.fill('60');pg.keyboard.press('Tab');pg.wait_for_timeout(300)
    foc=pg.evaluate("()=>document.activeElement&&document.activeElement.dataset.cc")
    ok(foc==f'{i0}:3','Tab moves to the next day (%s)'%foc)
    tot=pg.locator(f'#ctot-{i0}').inner_text()
    ok('2 sa 30 dk' in tot,'weekly total updates: %s'%tot)
    d=json.loads(pg.evaluate("localStorage.getItem('akis.v1')"))['tasks'][0]['cls']
    ok(d=={'1':90,'2':60},'saved per day %s'%d)
    ok('3 sa' in pg.locator(f'#ctot-{i1}').inner_text(),'old weekly hours still shown and used')
    ok(not errs,'no page errors %s'%errs[:2])
    pg.set_viewport_size({'width':390,'height':800});pg.wait_for_timeout(300);f.scroll_into_view_if_needed();pg.screenshot(path='/tmp/crs.png')
    b.close()
raise SystemExit(1 if fails else 0)
