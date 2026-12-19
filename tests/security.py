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
    # 6. Data from the sync server (someone else's server, or a server without encryption):
    #    own texts, numbers, course fields and the week plan must not bring markup or wild numbers
    c, pg = page(b)
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    st = json.loads(pg.evaluate("localStorage.getItem('akis.v1')"))
    sets = st['settings']
    sets['txt'] = {'tr': {'bStart': 'Başla<button data-act="sb-out" id="pwn1">Devam</button>', 'noPlan': '<a id="pwn5" href="https://evil.example">x</a>'}}
    sets['k'] = {'sync': 0, 'pwMin': 1, 'logRows': '5"><b id=pwn6>'}
    st['tasks'][0].update({'course': True, 'ects': '5"><b id="pwn2">X</b><i y="', 'expH': '1"><b id="pwn3">Y</b>', 'clsW': '2"><b id="pwn4">'})
    evil = {'tasks': st['tasks'], 'settings': sets, 'week': {'start': '9"><b id=pwn7>', 'days': {'1': {'p': {'t0': 'x"><b id=pwn8>'}, 'e': {}}}}}
    pg.evaluate("r=>{adoptMeta(r);renderAll();route()}", evil); pg.wait_for_timeout(300)
    found = []
    for h in ['simdi', 'plan', 'gorev', 'duzen', 'kayit', 'ekstra', 'ayar']:
        pg.evaluate("h=>location.hash=h", h); pg.wait_for_timeout(300)
        found += pg.evaluate("[...document.querySelectorAll('[id^=pwn]')].map(e=>e.id)")
    ok(not found, 'texts, course fields and the week plan from a server add no element (%s)' % sorted(set(found)))
    pg.evaluate("location.hash='ekstra'"); pg.wait_for_timeout(300)
    pg.evaluate("(()=>{const c=document.querySelector('#ultraon');if(c&&!c.checked)c.click()})()"); pg.wait_for_timeout(400)
    kk = pg.evaluate("['sync','pwMin'].map(k=>{const e=document.querySelector('[data-kn='+k+']');return e?+e.value:-1})")
    ok(kk == [5, 8], 'numbers from a server stay inside their limits %s' % kk)
    ok(not pg.errs, 'no page errors %s' % pg.errs[:2])
    c.close()

    # 7. A transfer link that unpacks to hundreds of megabytes
    import gzip, base64
    bomb = 'g' + base64.urlsafe_b64encode(gzip.compress(b'{"sessions":["' + b'a' * 300_000_000 + b'"]}', 6)).decode().rstrip('=')
    c, pg = page(b); asked = []; crashed = []
    pg.on('dialog', lambda d: (asked.append(1), d.dismiss())); pg.on('crash', lambda: crashed.append(1))
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    pg.goto(BASE + 'index.html#al=' + bomb); pg.reload(); pg.wait_for_timeout(4000)
    ok(not crashed and not asked and pg.locator('#v-simdi').count() == 1, 'a transfer link that unpacks to 300 MB is refused without filling the memory')
    c.close()
    # 8. A transfer link with odd settings (it now carries every setting): nothing breaks, unknown themes are dropped
    import base64 as _b64
    evil = {'sessions': [], 'tasks': [{'id': 't0', 'name': XSS, 'target': 1, 'color': '#123456', 'course': 'yes', 'ects': '5"><b id=pwn9>', 'cls': 'zz'}],
            'settings': {'skin': 'toString', 'custom': {'motif': 'constructor', 'bg': '#000'}, 'fs': '9000', 'lang': '<b>', 'sessH': 'toString',
                         'layout': {'ord': {'now': ['__proto__']}, 'hid': 'x'}, 'k': {'sync': 0}, 'txt': {'tr': {'bStart': XSS}}}}
    c, pg = page(b); pg.on('dialog', lambda d: d.accept())
    pg.goto(URL); pg.wait_for_timeout(500); onboard(pg)
    pg.goto(BASE + 'index.html#al=j' + _b64.urlsafe_b64encode(json.dumps(evil).encode()).decode().rstrip('=')); pg.reload(); pg.wait_for_timeout(1500)
    for h in ['simdi', 'plan', 'gorev', 'kayit', 'ekstra', 'ayar']:
        pg.evaluate("h=>location.hash=h", h); pg.wait_for_timeout(250)
    st = json.loads(pg.evaluate("localStorage.getItem('akis.v1')"))
    ok(st['settings']['skin'] != 'toString' and 'native code' not in pg.evaluate("document.querySelector('#deco').innerHTML") and st['settings'].get('fs', 100) in (90, 100, 115, 130, 150),
       'a transfer link can’t set an unknown theme or text size')
    ok(pg.evaluate('window.__xss||0') == 0 and pg.locator('#pwn9, nav img, #ctl img').count() == 0 and not pg.errs, 'a transfer link with odd values adds no markup and breaks nothing (%s)' % pg.errs[:2])
    c.close()
    b.close()

print('\n%d failed' % fails if fails else '\nAll security checks passed.')
raise SystemExit(1 if fails else 0)
