import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(ROOT+'index.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    for (x,y,i) in((10.5,6.5,0),(83.5,7.5,1)):
        print(g.evaluate("""([x,y,i])=>{const s=__sol,S=s.S;S.goal=0;Object.assign(S.seen,{snow:1,s0:1,s2:1,gt:1});S.drill=2;S.rv=S.rv||{x:0,y:0,d:1};S.ride=1;S.x=x;S.y=y;S.o2=170;S.tank=2;const o=s.LV[0].nodes.filter(o=>o.k===4)[i],r=[];for(const d of[2,3]){S.drill=d;s.goMine(o);let t=0;while(t<25&&S.charon===i&&!s.paused){s.tick(.05);t+=.05}r.push([d,S.charon,t.toFixed(1),s.solid(x|0,y|0)])}if(s.paused)s.close();return r}""",[x,y,i]))
    # out of air in the snow: rover stays, can be called home
    print(g.evaluate("()=>{const s=__sol,S=s.S;S.sales=1;S.rc[2]=9;S.o2=.02;for(let i=0;i<5&&!S.fails;i++)s.tick(.05);return[S.fails,S.ride,S.x,S.y,JSON.stringify(S.rv),S.rc[2]]}"));g.wait_for_timeout(3200);g.click('#sheet button');g.evaluate("__sol.rvMenu()");g.click('#rvC');print(g.evaluate("JSON.stringify(__sol.S.rv)"),E)
