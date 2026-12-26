import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    r=g.evaluate("""()=>{const s=__sol,S=s.S,out={};S.o2=1e9;S.drill=2;const o=s.nodes.find(o=>o.k===6);o.q=o.m;S.x=o.x+.5;S.y=o.y+1.6;s.goMine(o);let t=0,most=0;const a=S.ore[6];while(S.ore[6]===a&&t++<4000){s.tick(.03)}most=s.gas.length;out.got=S.ore[6]-a;out.puffs=most;s.P.mine=null;s.nodes.forEach(n=>{n.q=0;n.t=1e9});
     const sig=c=>{const d=c.getContext('2d').getImageData(0,0,36,40).data;let h=0;for(let i=0;i<d.length;i+=4)h=(h*31+(d[i+3]?d[i+1]:7))>>>0;return h};
     out.shapes=new Set([0,1,2,3,4,6,7].map(k=>sig(s.ORE[k][5]))).size;out.stages=[1,2,3,6].map(k=>new Set([1,2,3,4,5].map(q=>sig(s.ORE[k][q]))).size);return out}""");g.wait_for_timeout(1800);r["left"]=g.evaluate("__sol.gas.length")
    assert r=={'got':1,'puffs':13,'left':0,'shapes':7,'stages':[5,5,5,5]} and not E,(r,E)
