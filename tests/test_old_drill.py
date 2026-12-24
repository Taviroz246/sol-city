"""The old drill: needs its crew's key and 5 Meteor Bars, runs once, opens a pocket of Night Quartz, and stays open in the save."""
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(ROOT+'index.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    ev=lambda q:g.evaluate('()=>{const s=__sol,S=s.S;'+q+'}')
    n0=ev("return s.LV[1].nodes.length");assert ev("return s.RIG.room.concat(s.RIG.tun).every(([x,y])=>s.LV[1].G[s.id(x,y)]===1)"),'closed rock before'
    ev("S.heater=S.open=1;S.seen.cave=S.seen.f1=1;S.time=900;S.drill=2;S.st[15]=6;s.setLv(1);S.x=67.5;S.y=60.8;s.calcAir()");g.wait_for_timeout(100)
    if g.is_visible('#sheet button'):g.click('#sheet button')
    g.keyboard.down('ArrowUp');g.wait_for_timeout(250);g.keyboard.up('ArrowUp');g.wait_for_timeout(300)
    if g.is_visible('#sheet button'):g.click('#sheet button')          # the crew's key
    assert ev("return S.seen.key1")==1;ev("S.st[15]=4");g.wait_for_timeout(200);assert g.inner_text('#doB').strip()=='Old drill rig';g.click('#doB');assert '4/5' in g.inner_text('#sheet');g.click('#sheet .grid:last-child button')
    ev("S.st[15]=6");g.wait_for_timeout(200);g.click('#doB');g.click('text=Start it');assert ev("return S.st[15]")==1;o2=ev("return S.o2")
    g.wait_for_function("()=>!__sol.scn",timeout=30000);assert ev("return S.rig")==1 and ev("return s.LV[1].nodes.length")==n0+8 and ev("return S.o2")>o2-1.5,'no air is used during the scene'
    assert ev("return s.RIG.ore.every(([x,y])=>[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>s.LV[1].air[s.id(x+a,y+b)]<1e8))"),'every crystal can be reached'
    assert ev("return s.LV[1].G[s.id(83,57)]")is not None and ev("return s.LV[1].nodes.filter(o=>o.k===5).length")>0,'secret room keeps its cracked wall'
    ev("{const o=s.LV[1].nodes[s.LV[1].nodes.length-1];o.q=2;o.t=S.time}dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(400);g.click('#go');g.wait_for_timeout(300)
    assert ev("return[S.rig,s.LV[1].nodes.length,s.LV[1].nodes[s.LV[1].nodes.length-1].q]")==[1,n0+8,2] and ev("return s.LV[1].G[s.id(79,61)]")==0;g.wait_for_timeout(300);assert not g.is_visible('#doB')
    # a save from before the drill could run
    import json
    o=json.loads(g.evaluate("localStorage.getItem('solcity_save_v1')"));del o['rig'];o['nd1']=o['nd1'][:n0]
    c=g.context.browser.new_context(reduced_motion='reduce');h=c.new_page();h.add_init_script("localStorage.setItem('solcity_save_v1',%s)"%json.dumps(json.dumps(o)));h.goto(ROOT+'index.html');h.wait_for_timeout(400)
    r=h.evaluate("()=>[__sol.S.rig,__sol.LV[1].nodes.length,__sol.LV[1].G[__sol.id(79,61)]]");assert r==[0,n0,1],r
    assert not E,E;print('ok')
