import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    n=lambda:g.locator('#sheet .it.lock').count()
    g.evaluate("()=>{const S=__sol.S;S.sales=1;S.bs.store=2;__sol.shop()}");assert n()==4 and 'Not discovered yet' in g.inner_text('#sheet')
    t=g.inner_text('#sheet');assert not any(w in t for w in('Smelter','Drone Pad','Rover Garage','Workshop')),t          # shadows and hints only
    g.evaluate("()=>{const S=__sol.S;S.seen.d1=1;__sol.shop()}");assert n()==3 and 'Workshop' in g.inner_text('#sheet')     # known now, so it can be built
    g.evaluate("()=>{const S=__sol.S;for(const b of __sol.BLD)S.bs[b.i]=2;__sol.shop()}");assert n()==0 and 'Not discovered yet' not in g.inner_text('#sheet') and not E,E
