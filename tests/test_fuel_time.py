import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));ev=g.evaluate
    g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button');g.wait_for_timeout(300)
    base="{mined:300,sales:9,cash:500,time:1500,open:1,heater:1,bag:2,drill:2,tank:2,sown:1,bs:{store:2,bench:2,smelt:2},seen:{cave:1,f1:1,wreck:1},got:[9,9,9,0,0,0,90,9].concat(Array(17).fill(0)),x:48.5,y:88.5}"
    def old(fuel,q):
        ev("([f,q])=>{const S=__sol.S;Object.assign(S,%s,{fuel:f,sm:{on:1,m:'fuel',t:0,q}});S.st[6]=0;delete S.c16;delete S.c17;dispatchEvent(new Event('pagehide'))}"%base,[fuel,q]);g.goto(U);g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(1500)
    # an old save with more fuel than the new tank holds, and one with a paid batch (2 Methane) still on the belt
    old(52,[{'s':2,'f':.9,'k':6,'u':1}]);assert ev("__sol.S.fuel")==40
    old(10,[{'s':0,'f':.1,'k':6,'u':1}]);ev("()=>{for(let i=0;i<1200;i++)__sol.smelting(.05)}");assert ev("[__sol.S.fuel,__sol.S.sm.q.length]")==[11,0]
    # the promised time is the real time, near or far, and no Methane is lost or wasted
    T=[]
    for x,y in((None,None),(44,83)):
        ev("([x,y])=>{const s=__sol,S=s.S;S.fuel=10;S.st[6]=200;S.sm={on:1,m:'fuel',t:0,q:[]};const b=s.BLD.find(b=>b.i==='smelt');if(x){b.x=x;b.y=y}}",[x,y])
        r=ev("()=>{const s=__sol,S=s.S,b=s.belts(),p=s.fuelT(b);let t=0;while(S.fuel<40&&t<2000){s.smelting(.05);t+=.05}for(let i=0;i<900;i++)s.smelting(.05);return[b.n,p,t,S.st[6],S.fuel,S.sm.q.length,S.sm.h]}");assert abs(r[1]-r[2])<6 and r[3:]==[140,40,0,0],r;T.append(r[2])
    assert abs(T[0]-T[1])<20,T
    # an odd Methane waits for its pair, also through a switch to bars; one bar per ore
    r=ev("()=>{const s=__sol,S=s.S,go=n=>{for(let i=0;i<n*20;i++)s.smelting(.05)};S.fuel=0;S.st[6]=3;S.st[1]=5;S.st[9]=0;S.sm={on:1,m:'fuel',t:0,q:[]};go(60);const a=[S.fuel,S.sm.h,s.fuelIn()];S.sm.m=1;go(60);const c=[S.st[9],S.st[1]];S.sm.m='fuel';S.st[6]=1;go(40);return[a,c,S.fuel,S.sm.h]}");assert r==[[1,1,1.5],[5,0],2,0],r
    ev("()=>{const s=__sol,S=s.S,b=s.BLD.find(b=>b.i==='smelt');b.x=b.dx;b.y=b.dy;S.fuel=12;S.st[6]=200;S.sm={on:1,m:'fuel',t:0,q:[]}}");g.wait_for_timeout(16000);g.screenshot(path='/tmp/f0.png')
    ev("__sol.smeltMenu()");t=g.inner_text('#sheet');assert 'Full in about' in t and 'every 2 sec' in t;g.screenshot(path='/tmp/f1.png')
    ev("__sol.S.st[6]=5;__sol.S.sm.q=[]");assert 'more Methane' in ev("__sol.fuelSay()")
    ev("__sol.S.sm.m=2");assert 'makes bars' in ev("__sol.fuelSay()")
    ev("__sol.S.sm.m=1;__sol.S.st[1]=200;document.querySelector('#sheet .ft button:last-child').click()");g.wait_for_timeout(16000);g.screenshot(path='/tmp/f2.png');assert not E,E
