# Transfer link (Settings → My data): course info, pins, the week plan, settings and sessions reach the other device;
# a link with odd values breaks nothing.
import os
import json,base64
from playwright.sync_api import sync_playwright
URL=os.environ.get('FURL','http://localhost:8765/index.html')
fails=0
def ok(c,m):
    global fails
    print(('PASS ' if c else 'FAIL ')+m)
    if not c: fails+=1
def onboard(pg):
    for _ in range(14):
        btn=pg.locator('#onb:not([hidden]) button.pri:visible')
        if not btn.count(): break
        btn.first.click(); pg.wait_for_timeout(100)
    pg.evaluate("(()=>{const n=[...document.querySelectorAll('#onb button')].find(b=>/Hayır|No,/.test(b.textContent));n&&n.click();const b=document.querySelector('#onb:not([hidden]) button.pri');b&&b.click()})()");pg.wait_for_timeout(200)
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}),args=['--no-sandbox'])
    cA=b.new_context(locale='tr-TR');A=cA.new_page();errs=[];A.on('pageerror',lambda e:errs.append(str(e)))
    A.goto(URL);A.wait_for_timeout(600);onboard(A)
    # set up a rich state through localStorage like a long-time user
    st=json.loads(A.evaluate("localStorage.getItem('akis.v1')"))
    st['tasks'][0].update({'course':True,'ects':6,'clsW':3,'expH':5,'pin':True,'cls':{'1':90}})
    st['week']={'start':540,'end':1020,'lunch':60,'admin':30,'days':{'1':{'p':{st['tasks'][0]['id']:120},'e':{}}}}
    st['settings'].update({'fs':115,'font':'atk','k':{'logRows':25},'txt':{'tr':{'bStart':'Hadi'}},'anim':True})
    st['sessions']=[{'id':'s1','task':st['tasks'][0]['id'],'start':1766000000000,'end':1766001800000,'focus':1800000,'ints':[]}]
    A.evaluate("t=>{localStorage.setItem('akis.v1',t)}",json.dumps(st));A.reload();A.wait_for_timeout(1000)
    A.evaluate("location.hash='ayar'");A.wait_for_timeout(300)
    A.evaluate("document.querySelector('[data-act=xfer-make]').click()");A.wait_for_timeout(800)
    link=A.evaluate("document.querySelector('#xferlink').value")
    cB=b.new_context(locale='en-GB');B=cB.new_page();B.on('dialog',lambda d:d.accept());B.on('pageerror',lambda e:errs.append(str(e)))
    B.goto(URL);B.wait_for_timeout(500);B.goto(link);B.reload();B.wait_for_timeout(2000)
    sb=json.loads(B.evaluate("localStorage.getItem('akis.v1')"))
    t0=sb['tasks'][0]
    ok(t0.get('course') and t0.get('ects')==6 and t0.get('clsW')==3 and t0.get('expH')==5 and t0.get('pin') and t0.get('cls')=={'1':90},'course info and pin arrive %s'%{k:t0.get(k) for k in ['course','ects','clsW','expH','pin','cls']})
    ok(sb.get('week') and sb['week']['days']['1']['p'].get(t0['id'])==120,'week plan arrives')
    ss=sb['settings']
    ok(ss.get('fs')==115 and ss.get('font')=='atk' and ss.get('k',{}).get('logRows')==25 and ss.get('txt',{}).get('tr',{}).get('bStart')=='Hadi' and ss.get('anim')==True and ss.get('lang')=='tr','settings arrive (text size, font, numbers, own texts, motion, language)')
    ok(len(sb['sessions'])==1,'sessions arrive')
    ok(B.evaluate("document.documentElement.lang||''").startswith('tr') or 'Sayaç' in B.locator('nav').inner_text(),'language switched to the sender’s')
    # hostile link: odd settings values must not break anything
    evil={'sessions':[],'tasks':[{'id':'t0','name':'x','target':1,'color':'#123456','course':'yes','ects':'abc','cls':'zz'}],
          'settings':{'skin':'toString','custom':{'motif':'constructor','bg':'#000'},'fs':'9000','lang':'<b>','layout':{'ord':{'now':['__proto__']},'hid':'x'},'k':{'sync':0},'workdays':'1,2'}}
    lk=URL+'#al=j'+base64.urlsafe_b64encode(json.dumps(evil).encode()).decode().rstrip('=')
    cC=b.new_context(locale='tr-TR');C=cC.new_page();C.on('dialog',lambda d:d.accept());cerr=[];C.on('pageerror',lambda e:cerr.append(str(e)))
    C.goto(URL);C.wait_for_timeout(500);C.goto(lk);C.reload();C.wait_for_timeout(1500)
    for h in ['simdi','plan','gorev','duzen','kayit','ekstra','ayar','simdi']:
        C.evaluate("h=>location.hash=h",h);C.wait_for_timeout(250)
    sc=json.loads(C.evaluate("localStorage.getItem('akis.v1')"))
    deco=C.evaluate("document.querySelector('#deco').innerHTML")
    ok('native code' not in deco and sc['settings']['skin']!='toString' and isinstance(sc['settings'].get('fs',100),(int,float)),'odd theme and text size values are dropped (skin=%s fs=%s)'%(sc['settings']['skin'],sc['settings'].get('fs')))
    ok(not cerr,'hostile link causes no page errors %s'%cerr[:3])
    ok(not errs,'no page errors %s'%errs[:3])
    b.close()
raise SystemExit(1 if fails else 0)
