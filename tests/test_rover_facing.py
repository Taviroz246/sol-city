"""The rover turns to face where it drives, keeps that facing when parked, and old saves without it still load."""
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(ROOT+'index.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    ev=lambda q:g.evaluate("()=>{const s=__sol,S=s.S;"+q+"}")
    ev("S.sales=1;S.bs={store:2,bench:2,garage:2};S.rv={x:48.5,y:89.5,d:1};S.seen.wreck=1;S.x=48.5;S.y=89.5;s.ride();S.x=38.5;S.y=9.5;S.o2=130;S.tank=1")
    for k,f in[('ArrowRight','side'),('ArrowDown','down'),('ArrowLeft','side'),('ArrowUp','up')]:
        g.keyboard.down(k);g.wait_for_timeout(400);g.keyboard.up(k);g.wait_for_timeout(60);assert ev("return S.rv.f")==f,(k,ev("return S.rv.f"))
    ev("S.x=48.5;S.y=89.5;s.ride()");g.wait_for_timeout(200);assert ev("return S.ride?1:0")==0 and ev("return S.rv.f")=='up'
    ev("delete S.rv.f;dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(400);assert ev("return !!S.rv")
    assert not E,E;print('ok')
