import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)))
    g.add_init_script("(()=>{let t=0,q=[];performance.now=()=>t;window.requestAnimationFrame=f=>q.push(f);window.__step=d=>{t+=d;const r=q;q=[];r.forEach(f=>f(t))}})()")
    g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    r=g.evaluate("""()=>{const s=__sol,S=s.S;__step(900);s.close();S.bag=2;S.drill=1;S.bs.store=2;s.LV[0].ex.fill(1);const o=s.nodes.find(o=>o.k===0&&o.m>=4&&!s.solid(o.x+1,o.y)&&Math.hypot(o.x-48,o.y-86)>10);S.x=o.x+1.5;S.y=o.y+.5;S.o2=90;s.goMine(o);let idle=0,frames=0,start=0;const q0=o.q;while(o.q>0&&frames<2000){__step(1000/60);frames++;if(s.P.dig)start=1;else if(start)idle++}const end=s.P.dig;for(let i=0;i<30;i++)__step(1000/60);return{mined:q0-o.q,frames,idle,end}}""")
    print(r,E);assert not E and r['mined']>=4 and r['idle']==0
