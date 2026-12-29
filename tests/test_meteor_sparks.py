import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    DIG="""k=>{const s=__sol,S=s.S,o=s.nodes.find(o=>o.k===k);s.nodes.forEach(n=>{n.q=0;n.t=1e9});o.q=o.m;S.o2=1e9;S.drill=2;s.hots.length=0;S.x=o.x+.5;S.y=o.y+1.6;s.goMine(o);let t=0,most=0;const a=S.ore[k];while(S.ore[k]===a&&t++<4000){s.tick(.03);most=Math.max(most,s.hots.length)}s.P.mine=null;o.q=0;return[S.ore[k]-a,most]}"""
    f=g.evaluate(DIG,0);m=g.evaluate(DIG,7);g.wait_for_timeout(2200);left=g.evaluate("__sol.hots.length")
    assert f==[1,0] and m[0]==1 and 25<m[1]<=150 and left==0 and not E,(f,m,left,E)
    g.evaluate("""()=>{const o=__sol.nodes.find(o=>o.k===7);for(let i=0;i<50;i++)__sol.sparks(o,34,1.3)}""");assert g.evaluate("__sol.hots.length")<=150
