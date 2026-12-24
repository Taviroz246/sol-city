"""The workshop is a board of plans: never empty, silhouettes keep their secret, plans appear with a reason."""
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)))
    g.goto(ROOT+'index.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    ev=lambda q:g.evaluate("()=>{const s=__sol,S=s.S;"+q+"}")
    T=lambda:ev("s.benchMenu();const t=document.getElementById('sheet').textContent;s.close();return t")
    t=T();assert t.count('???')==4 and 'Heater' not in t and 'Smelter' not in t,t
    ev("S.seen.d1=1");t=T();assert t.count('???')==3 and '1 of 3' in t
    # cave: the plan is revealed on the spot
    ev("const q=s.D.cave;S.x=q.x+.5;S.y=q.y+6.5");g.keyboard.down('ArrowUp');g.wait_for_timeout(900);g.keyboard.up('ArrowUp');t=g.inner_text('#sheet');assert 'New plan' in t and 'Heater' in t,t
    t=T();assert t.count('???')==2 and 'Heater' in t
    ev("S.heater=S.built=S.sown=S.eng=1");t=T();assert '???' not in t and t.count('✓')==4,t
    # no Gudang: the smelter waits, and crafting it leads to the Gudang first
    ev("S.eng=S.sown=0;S.bs={bench:2};S.sales=1;S.seen.f1=1;S.st[7]=9;S.cash=900;S.x=48.5;S.y=88.5;s.benchMenu()");g.click('[data-w=smelt]');g.click('#sheet button >> text=Place it now');assert ev("return s.place.i")=='store'
    g.click('#noB');ev("s.shop()");assert g.is_disabled('[data-b=smelt]');ev("s.close()")
    # an old save with a waiting pad and garage still loads
    ev("S.bs={store:2,bench:2,pad:1,garage:1};S.rv=null;S.built=0;delete S.c15;dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(1500);assert ev("return S.bs.pad+S.bs.garage")==2
    assert not E,E;print('ok')
