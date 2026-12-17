import asyncio
from playwright.async_api import async_playwright
import os
URL=os.environ.get('FURL','http://localhost:8765/')
OUT=os.environ.get('SHOTS','/tmp/')

class H:
    async def start(self, phone=False, clock=True, locale='tr-TR', storage=None, color='light', csp=False):
        self.p=await async_playwright().start()
        self.b=await self.p.chromium.launch(**({'executable_path':os.environ['CHROME']} if os.environ.get('CHROME') else {}),args=['--no-sandbox'])
        vp={'width':390,'height':844} if phone else {'width':1366,'height':850}
        self.ctx=await self.b.new_context(bypass_csp=not csp,viewport=vp,is_mobile=phone,has_touch=phone,locale=locale,color_scheme=color,storage_state=storage)
        await self.ctx.grant_permissions(['notifications','clipboard-read','clipboard-write'],origin='http://localhost:8765')
        self.pg=await self.ctx.new_page()
        self.errs=[]; self.dialogs=[]
        self.pg.on('pageerror',lambda e: self.errs.append(str(e)))
        self.pg.on('console',lambda m: self.errs.append('console.'+m.type+': '+m.text) if m.type in('error','warning') else None)
        self.pg.on('dialog',lambda d: (self.dialogs.append(d.type+': '+d.message), asyncio.ensure_future(d.accept())))
        if clock: await self.pg.clock.install()
        await self.pg.goto(URL); await self.pg.wait_for_timeout(600)
        return self
    async def js(self,code,*a): return await self.pg.evaluate(code,*a)
    async def shot(self,name,full=False): await self.pg.screenshot(path=OUT+name+'.png',full_page=full)
    async def act(self,a,idx=0):
        n=await self.js(f"""(()=>{{const els=[...document.querySelectorAll('[data-act="{a}"]')].filter(e=>e.offsetParent!==null||getComputedStyle(e).position==='fixed');if(!els[{idx}])return 'NOTFOUND:'+document.querySelectorAll('[data-act="{a}"]').length;els[{idx}].click();return 'ok'}})()""")
        await self.pg.wait_for_timeout(250); return n
    async def click_text(self,txt,sel='button'):
        r=await self.js("""([t,s])=>{const els=[...document.querySelectorAll(s)].filter(e=>e.offsetParent!==null&&e.innerText.trim()===t);if(!els.length)return 'NOTFOUND';els[0].click();return 'ok'}""",[txt,sel])
        await self.pg.wait_for_timeout(250); return r
    async def visible_buttons(self):
        return await self.js("""[...document.querySelectorAll('button,a,[role=button],input,select,textarea')].filter(e=>{const r=e.getBoundingClientRect();return e.offsetParent!==null&&r.width>0&&r.bottom>0&&r.top<innerHeight}).map(e=>(e.dataset.act||e.id||e.tagName)+' | '+(e.innerText||e.value||e.placeholder||e.getAttribute('aria-label')||'').trim().slice(0,50))""")
    async def text(self): return await self.js("document.querySelector('main')?document.querySelector('main').innerText:document.body.innerText")
    async def ff(self,ms): await self.pg.clock.fast_forward(ms); await self.pg.wait_for_timeout(300)
    async def S(self): return await self.js("JSON.parse(localStorage.getItem('akis.v1'))")
    async def close(self): await self.b.close(); await self.p.stop()
