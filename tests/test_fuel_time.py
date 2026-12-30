import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));ev=g.evaluate
    # an old save with more fuel than the new tank holds, and a bar still on the belt
    g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button');g.wait_for_timeout(300)
    base="{mined:300,sales:9,cash:500,time:1500,open:1,heater:1,bag:2,drill:2,tank:2,sown:1,bs:{store:2,bench:2,smelt:2},seen:{cave:1,f1:1,wreck:1},got:[9,9,9,0,0,0,90,9].concat(Array(17).fill(0)),x:48.5,y:88.5}"
    ev("()=>{const S=__sol.S;Object.assign(S,%s,{fuel:52,sm:{on:1,m:'fuel',t:0,q:[{s:2,f:.9,k:6,u:1}]}});delete S.c16;dispatchEvent(new Event('pagehide'))}"%base)
    g.goto(U);g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(1500);assert ev("__sol.S.fuel")==40,ev("__sol.S.fuel")
    # the time it promises is the time it takes
    for x,y in((None,None),(44,83)):
        ev("([x,y])=>{const s=__sol,S=s.S;S.fuel=10;S.st[6]=200;S.sm={on:1,m:'fuel',t:0,q:[]};const b=s.BLD.find(b=>b.i==='smelt');if(x){b.x=x;b.y=y}}",[x,y])
        r=ev("()=>{const s=__sol,S=s.S,b=s.belts(),p=s.fuelT(b);let t=0;while(S.fuel<40&&t<2000){s.smelting(.05);t+=.05}return[b.n,p,t]}");print(r);assert abs(r[1]-r[2])<25,r
    ev("()=>{const s=__sol,S=s.S,b=s.BLD.find(b=>b.i==='smelt');b.x=b.dx;b.y=b.dy;S.fuel=12;S.st[6]=200;S.sm.q=[]}")
    r=ev("()=>{const s=__sol,a=performance.now(),z=s.bestSpot();return[s.belts().n,z,s.why('smelt',z.x,z.y),Math.round(performance.now()-a)]}");print(r);assert r[1]['n']<r[0] and not r[2]
    ev("__sol.smeltMenu()");t=g.inner_text('#sheet');print(t[:330]);assert 'Full in about' in t and 'Move the Smelter closer' in t;g.screenshot(path='/tmp/f1.png')
    ev("__sol.S.st[6]=5;__sol.S.sm.q=[]");assert 'more Methane' in ev("__sol.fuelSay()")
    ev("__sol.S.sm.m=2");assert 'makes bars' in ev("__sol.fuelSay()");ev("__sol.S.sm.m='fuel';__sol.S.st[6]=200;__sol.gateMenu()");g.screenshot(path='/tmp/f2.png');ev("__sol.missions()");g.screenshot(path='/tmp/f3.png')
    ev("__sol.S.fuel=40;__sol.smeltMenu()");t=g.inner_text('#sheet');assert 'tank is full' in t and 'closer and' not in t and not E,E
