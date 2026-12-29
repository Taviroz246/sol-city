import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button');g.wait_for_timeout(300)
    # a new player is led to the first ore, then back to the ship
    assert g.evaluate("(()=>{const s=__sol,t=s.goalPos();return s.nudge>0&&!!s.LV[0].nodes.find(o=>o.k===0&&o.x===t.x&&o.y===t.y)})()")
    g.evaluate("__sol.S.mined=1;__sol.goals&&__sol.goals()");g.wait_for_timeout(500);assert g.evaluate("(()=>{const s=__sol,t=s.goalPos();return s.S.goal===1&&t.x===s.D.base.x})()")
    # the way shows again when the player gets no closer for a while
    g.evaluate("()=>{const s=__sol,S=s.S;s.ex.fill(1);Object.assign(S.seen,{d1:1,d2:1,d3:1});S.sales=1;S.goal=10;S.x=48;S.y=62;S.o2=1e9}");g.wait_for_timeout(300)
    r=g.evaluate("(()=>{const s=__sol;for(let i=0;i<80;i++)s.wayTick(.1);const a=s.nudge;for(let i=0;i<170;i++)s.wayTick(.1);return[a,s.nudge]})()");assert r[0]==0 and r[1]>0,r
    # signs keep clear of the goal bar and the buttons
    r=g.evaluate("(()=>{const w=__sol.wayB;return[w.t-document.getElementById('goal').getBoundingClientRect().bottom,innerHeight-w.b]})()");assert r[0]>=30 and r[1]>=30,r
    # underground there is no goal sign (Boss: caves are to be remembered)
    g.evaluate("()=>{const s=__sol;s.S.seen.f1=s.S.seen.cv=1;s.setLv(1)}");assert g.evaluate("__sol.goalPos()") is None and not E,E
