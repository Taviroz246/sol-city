import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    # every note has a place in the story, and the journal stays out of the way until there is one
    assert g.evaluate("(()=>{const s=__sol,a=s.LV.flatMap(l=>l.box.map(b=>b.i)).sort().join();return a===[...s.STORY].sort().join()})()")
    g.evaluate("__sol.menu()");assert g.query_selector('#mN') is None;g.evaluate("__sol.close()")
    # Star Ice is left out of "Sell all", but sells by hand
    assert g.evaluate("(()=>{const s=__sol,S=s.S;S.st[3]=5;S.st[11]=2;S.st[0]=4;const f=s.freeAll();s.sell();const a=[f[3],f[11],f[0],S.st[3],S.st[11]];const z=f.map(()=>0);z[3]=5;s.sell(z);return[...a,S.st[3]]})()")==[0,0,4,5,2,0]
    # the lamp: dead, on for the crew's heirs. The gift comes once, only after the last note
    g.evaluate("()=>{const S=__sol.S;for(const i of __sol.STORY)S.seen[i]=1;S.seen.h2=0;__sol.crewGift()}");assert g.evaluate("[!!__sol.S.seen.crew,__sol.lampOn(),__sol.found().length]")==[False,0,9]
    g.evaluate("()=>{const S=__sol.S,b=__sol.LV[0].box.find(b=>b.i==='h2');__sol.S.x=b.x+.5;S.y=b.y+.5;__sol.boxes()}");g.wait_for_timeout(150);assert "Explorer's chest" in g.inner_text('#sheet')
    g.click('#sheet button');g.wait_for_timeout(150);assert 'Tucked behind' in g.inner_text('#sheet');g.click('#sheet button');g.wait_for_timeout(150);assert "driller's lamp" in g.inner_text('#sheet').lower();g.click('#sheet button')
    assert g.evaluate("[!!__sol.S.seen.crew,__sol.lampOn(),__sol.paused]")==[True,1,False];g.evaluate("__sol.crewGift()");assert not g.evaluate("__sol.paused")
    g.evaluate("__sol.menu()");g.click('#mN');g.wait_for_timeout(150);assert g.locator('.note').count()==10 and not E,E
