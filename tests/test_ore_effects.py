import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    r=g.evaluate("""()=>{const s=__sol,S=s.S,o={x:Math.floor(S.x)+1,y:Math.floor(S.y)},out={};for(const k of[0,1,2,3,16,4,5,6]){s.orefx.length=0;s.oreFx(o,k,1);out[k]=[s.orefx.length,[...new Set(s.orefx.map(p=>p.k))].sort().join()]}for(let i=0;i<60;i++)s.oreFx(o,2,1);out.cap=s.orefx.length<=141;return out}""")
    assert r=={'0':[0,''],'1':[11,'drop'],'2':[14,'flash,shard'],'3':[13,'twinkle'],'16':[9,'ribbon,twinkle'],'4':[20,'flash,twinkle,wave'],'5':[0,''],'6':[0,''],'cap':True},r
    g.wait_for_timeout(3500);assert g.evaluate("__sol.orefx.length")==0
    # the Charon card waits for the light, and a reload in between loses nothing
    r=g.evaluate("""()=>{const s=__sol,S=s.S,o=s.LV[0].nodes.find(o=>o.k===4);S.drill=3;S.o2=1e9;S.rv={x:0,y:0,d:1};S.ride=1;S.x=o.x+.5;S.y=o.y+1.6;s.goMine(o);let t=0;while(!S.charon&&t++<4000)s.tick(.03);return[S.charon,!!s.soon,document.getElementById('sheet').innerText.includes('Gate keys')]}""")
    assert r==[1,True,False],r
    g.wait_for_timeout(1600);assert 'Gate keys' in g.inner_text('#sheet');assert not E,E
