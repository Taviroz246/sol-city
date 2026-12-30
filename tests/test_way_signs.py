import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
s=open(pathlib.Path(__file__).resolve().parents[1]/'index.html').read()
assert 'goalPos' not in s and 'purple arrow' not in s and 'red arrow' not in s      # only home gets a sign (Boss)
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button');g.wait_for_timeout(400)
    # count what the home sign draws: nothing at the base, a badge when far, and in a cave only below the return line
    g.evaluate("""()=>{const q=CanvasRenderingContext2D.prototype,f=q.fillText;window.m=0;q.fillText=function(t,...a){if(/^\\d+ m$/.test(t))window.m++;return f.call(this,t,...a)}}""")
    def far():g.evaluate("window.m=0");g.wait_for_timeout(500);return g.evaluate("window.m")
    assert far()==0
    g.evaluate("()=>{const s=__sol,S=s.S;s.ex.fill(1);S.sales=1;S.x=48;S.y=62;S.o2=1e9}");assert far()>5
    r=g.evaluate("(()=>{const w=__sol.wayB;return[w.t-document.getElementById('goal').getBoundingClientRect().bottom,innerHeight-w.b]})()");assert r[0]>=30 and r[1]>=30,r
    g.evaluate("()=>{const s=__sol,S=s.S;S.seen.f1=S.seen.cv=1;s.setLv(1);s.ex.fill(1);const n=s.LV[1].port[0];S.x=n.x+7;S.y=n.y+3;S.o2=1e9}");g.wait_for_timeout(300);assert far()==0
    g.evaluate("__sol.S.o2=2.4");g.wait_for_timeout(200);g.evaluate("window.m=0");g.wait_for_timeout(400);assert g.evaluate("window.m")>5 and not E,E
