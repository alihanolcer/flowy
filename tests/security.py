# Security regression tests. Each one runs a real attack against the page and checks
# that it no longer works. Everything is local: fake servers, fake people, fake data.
#
#   FURL=http://localhost:8765/index.html CHROME=/usr/bin/google-chrome python security.py
#
# The page's own Content-Security-Policy stays on here (unlike regression.py, which
# turns it off to inject axe), because the CSP is part of what is being tested.
# The room test is adapted from a proof of concept written in another session
# (exploit.py / room_xss.py): against 2026.12.16 the same attack stole the sign-in
# token and all local data.
import json, os, time
from playwright.sync_api import sync_playwright

URL = os.environ.get('FURL', 'http://localhost:8765/index.html')
BASE = URL.rsplit('/', 1)[0] + '/'
fails = 0
def ok(c, m):
    global fails
    print(('PASS ' if c else 'FAIL ') + m)
    if not c: fails += 1

XSS = '<img src=x onerror="window.__xss=1">'

# A fake Supabase Realtime socket. It answers the room join with one friendly and one
# malicious member. In an encrypted room it encrypts them with the room secret, as a real
# member would; it also sends one plaintext frame, which an encrypted room must ignore.
ROOM_INIT = r"""
window.__xss=0;
(()=>{const SEC=%s,XSS=%s;
 const ub=x=>Uint8Array.from(atob(x.replace(/-/g,'+').replace(/_/g,'/')+'==='.slice((x.length+3)%%4)),c=>c.charCodeAt(0));
 const b64=u=>btoa(String.fromCharCode(...new Uint8Array(u)));
 class FakeWS{constructor(u){this.url=u;this.readyState=1;this.n=0;setTimeout(()=>this.onopen&&this.onopen(),0)}
  async send(){if(this.n++)return;const k=await crypto.subtle.importKey('raw',ub(SEC),'AES-GCM',false,['encrypt']);
   const peers=[{from:'friend1',name:'Ayse',state:'focus',mode:'together',task:'Okuma',min:42,goal:'Bolum 3'},
                {from:'evil1',name:'Mallory'+XSS,state:XSS,mode:'together',task:XSS,min:XSS,goal:XSS}];
   for(const p of peers){const iv=crypto.getRandomValues(new Uint8Array(12));const ct=await crypto.subtle.encrypt({name:'AES-GCM',iv},k,new TextEncoder().encode(JSON.stringify({ev:'hi',p})));
    this.onmessage&&this.onmessage({data:JSON.stringify({event:'broadcast',payload:{event:'e',payload:{iv:b64(iv),ct:b64(ct)}}})})}
   this.onmessage&&this.onmessage({data:JSON.stringify({event:'broadcast',payload:{event:'msg',payload:{from:'outsider',name:'X',text:'plain '+XSS}}})})}
  close(){this.readyState=3}}
 window.WebSocket=FakeWS})();
"""

def page(b, **kw):
    c = b.new_context(bypass_csp=False, locale='tr-TR', viewport={'width': 390, 'height': 844}, **kw)
    pg = c.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    return c, pg

def onboard(pg):
    for _ in range(14):
        btn = pg.locator('#onb:not([hidden]) button.pri:visible')
        if not btn.count(): break
        btn.first.click(); pg.wait_for_timeout(100)

with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}), args=['--no-sandbox'])

    # 1. A malicious member of an encrypted study room
    sec = 'AAECAwQFBgcICQoLDA0ODw'
    c, pg = page(b)
    pg.add_init_script(ROOM_INIT % (json.dumps(sec), json.dumps(XSS)))
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    pg.evaluate("s=>{localStorage.setItem('flowy.sbcfg',JSON.stringify({url:'https://myproj.supabase.co',key:'sb_publishable_x'}));localStorage.setItem('flowy.sb',JSON.stringify({access_token:'SECRET',refresh_token:'R',expires_at:Date.now()+3e6,user:{id:'u',email:'a@b.c'}}));localStorage.setItem('flowy.room',JSON.stringify({code:'abcdef12',srv:{url:'https://myproj.supabase.co',key:'k'},sec:s}))}", sec)
    pg.route('https://myproj.supabase.co/**', lambda r: r.fulfill(status=200, content_type='application/json', body='[]'))
    pg.reload(); pg.wait_for_timeout(2500)
    box = pg.evaluate("(document.querySelector('#roombox')||{}).innerText||''")
    ok('Ayse' in box and 'Bolum 3' in box, 'room works: the friendly member and her goal are shown')
    ok(pg.evaluate('window.__xss') == 0, 'a malicious room member runs no script')
    ok(pg.locator('#roombox img').count() == 0, 'no element from a member’s text reaches the page')
    ok('plain' not in box, 'an unencrypted frame is ignored in an encrypted room')
    c.close()

    # 2. A malicious backup file
    c, pg = page(b)
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    evil = {"sessions": [{"id": "../meta/state", "task": "t0", "start": 1, "focus": 60000},
                         {"id": "ok1", "task": "t0", "start": int(time.time() * 1000) - 3600000, "focus": 600000, "did": XSS, "rating": 99}],
            "tasks": [{"id": "t0", "name": XSS, "color": "red;background:url(https://evil.example/x)", "target": 5}],
            "plans": {"__proto__": {"polluted": 1}, "2026-12-17": {"t0": 30}},
            "settings": {"custom": {"bg": "red;}*{display:none"}}}
    pg.evaluate("t=>importText(t)", json.dumps(evil)); pg.wait_for_timeout(400)
    pg.evaluate("location.hash='#kayit'"); pg.wait_for_timeout(400)
    st = json.loads(pg.evaluate("localStorage.getItem('akis.v1')"))
    ok([s['id'] for s in st['sessions']] == ['ok1'], 'a session id that could rewrite a server path is dropped')
    ok(st['tasks'][0]['color'] == '#888888' and st['sessions'][0].get('rating') == 5, 'colours and numbers from a backup are checked')
    ok(pg.evaluate("({}).polluted") is None and '__proto__' not in st['plans'], 'no prototype pollution from a backup')
    ok(pg.evaluate('window.__xss||0') == 0, 'text from a backup runs no script')
    c.close()

    # 3. Links that try to connect the person to someone else's server or account
    c, pg = page(b)
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    pg.goto(BASE + 'index.html#cihaz&u=https%3A%2F%2Fevilproj.supabase.co&k=sb_publishable_abc'); pg.reload(); pg.wait_for_timeout(1200)
    ok(pg.evaluate("localStorage.getItem('flowy.sbcfg')") is None and pg.locator('[data-act=dj-yes]').count() == 1, 'a device link asks before changing the sync server')
    calls = []
    def auth(r):
        calls.append(r.request.url)
        if '/auth/v1/user' in r.request.url: r.fulfill(status=200, content_type='application/json', body=json.dumps({'id': 'evil', 'email': 'kotu@ornek.com'}))
        else: r.fulfill(status=204, body='')
    c.route('https://myproj.supabase.co/**', auth)
    pg.evaluate("localStorage.setItem('flowy.sbcfg',JSON.stringify({url:'https://myproj.supabase.co',key:'sb_publishable_x'}))")
    pg.goto(BASE + 'index.html#access_token=AAA&refresh_token=BBB&expires_in=3600&type=signup'); pg.reload(); pg.wait_for_timeout(1500)
    ok(pg.evaluate("localStorage.getItem('flowy.sb')") is None and pg.locator('[data-act=fl-yes]').count() == 1, 'an email sign-in link from someone else asks first')
    pg.goto(BASE + 'index.html#oda=abcdef12'); pg.reload(); pg.wait_for_timeout(1200)
    ok(pg.evaluate("localStorage.getItem('flowy.room')") is None, 'an old unencrypted room link is not joined')
    c.close()

    # 4. A translation file with markup
    c, pg = page(b)
    pg.route('**/lang/de.json', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps({'navNow': XSS + 'Timer', 'navPlanTab': 'Planen'})))
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    pg.evaluate("location.hash='#ayar'"); pg.wait_for_timeout(300); pg.select_option('#lang', 'de'); pg.wait_for_timeout(1200)
    ok(pg.locator('nav img').count() == 0 and pg.evaluate('window.__xss||0') == 0 and 'Planen' in pg.locator('nav').inner_text(), 'markup in a translation is dropped, plain text stays')
    c.close()

    # 5. Framed by another site (clickjacking)
    c, pg = page(b)
    pg.set_content('<iframe src="%s" width=400 height=600></iframe>' % URL); pg.wait_for_timeout(1500)
    ok(pg.frames[1].locator('#framed').count() == 1, 'inside another site’s frame Flowy only offers to open in its own tab')
    c.close()
    b.close()

print('\n%d failed' % fails if fails else '\nAll security checks passed.')
raise SystemExit(1 if fails else 0)
