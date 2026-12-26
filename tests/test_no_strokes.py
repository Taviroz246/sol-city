# Firefox stutters on lines stroked every frame (worst when dashed): poles, ropes and the drone beam must not use them
import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    g.evaluate("""()=>{const s=__sol,S=s.S;S.sales=3;S.o2=1e6;S.npole=4;S.poles.push({x:58.5,y:83.5},{x:66.5,y:85.5},{x:90.5,y:30});s.calcAir();S.x=62;S.y=86.8;s.cam.x=60;s.cam.y=84;const q=document.getElementById('c').getContext('2d');window.K=0;for(const m of['stroke','setLineDash'])q[m]=()=>{K++}}""")
    g.wait_for_timeout(900);n=g.evaluate('K');on=g.evaluate('__sol.S.poles.map(p=>p.on)');assert n==0 and on==[1,1,0] and not E,(n,on,E)
