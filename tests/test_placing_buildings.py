import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));n=[0]
    def shot():n[0]+=1;g.screenshot(path=f'{n[0]}.png')
    U=ROOT
    g.goto(U+'index.html');g.wait_for_timeout(400);g.click('#go');g.click('#sheet button')
    print(g.evaluate("()=>{const s=__sol,c={};for(let y=76;y<95;y++)for(let x=39;x<58;x++){const w=s.why('store',x,y)||'ok';c[w]=(c[w]||0)+1}return[c,s.BLD.map(b=>[b.i,s.why(b.i,b.x,b.y)])]}"))
    g.evaluate("Object.assign(__sol.S,{mined:9,sales:0,ore:[8,0,0,0,0,0,0,0]});0");g.wait_for_timeout(1000);g.click('#shopB');g.click('#quick');g.click('#sheet .grid:last-child button');g.wait_for_timeout(1400);print('auto',g.evaluate('__sol.place'));assert not g.evaluate('__sol.place'),'nothing may be forced';g.wait_for_timeout(1500);assert not g.evaluate('__sol.place')
    assert 'todo' in g.get_attribute('#shopB','class');g.click('#shopB');g.click('[data-b=store]');g.wait_for_timeout(600);assert g.evaluate('__sol.place.i')=='store';shot()
    # drag it with a finger
    q=g.evaluate('__sol.toCss(__sol.place.x+1,__sol.place.y+.4)');g.mouse.move(*q);g.mouse.down();g.mouse.move(q[0]+60,q[1]+70,steps=4);g.wait_for_timeout(100);g.mouse.move(q[0]+175,q[1]+70,steps=4);g.wait_for_timeout(100);shot();print(g.evaluate('[__sol.place.x,__sol.place.y,document.getElementById("goal").textContent,document.getElementById("putB").disabled]'))
    # find a valid spot by the south, tap it
    v=g.evaluate("()=>{const s=__sol;let r=null;for(let y=90;y<94;y++)for(let x=44;x<52;x++)if(!r&&!s.why('store',x,y))r=[x,y];return r}");g.mouse.up();g.wait_for_timeout(500);q=g.evaluate(f'__sol.toCss({v[0]+1},{v[1]+.5})');g.touchscreen.tap(*q);g.wait_for_timeout(400);print(v,g.evaluate('[__sol.place.x,__sol.place.y]'));g.click('#putB');g.wait_for_timeout(400);print('put',g.evaluate('[__sol.S.bs,__sol.S.bp,__sol.place]'))
    # later: skip one, then place from the hub
    g.evaluate("Object.assign(__sol.S.seen,{d1:1,wreck:1});0");g.wait_for_timeout(1500);assert not g.evaluate('__sol.place');assert g.evaluate("__sol.unplaced().map(b=>b.i).join()")=='bench','garage waits for the rover'
    g.click('#shopB');g.click('[data-b=bench]');g.wait_for_timeout(300);g.click('#noB');g.wait_for_timeout(1300);assert not g.evaluate('__sol.place')
    g.click('#shopB');g.click('[data-b=bench]');g.wait_for_timeout(300);g.click('#putB');g.wait_for_timeout(900);assert g.evaluate('__sol.S.bs.bench')==2
    g.evaluate("__sol.S.rv={x:46.5,y:89.5,d:1};0");assert g.evaluate("__sol.unplaced().map(b=>b.i).join()")=='garage'
    g.click('#shopB');g.click('#arr');g.wait_for_timeout(600);shot();q=g.evaluate("(()=>{const b=__sol.BLD[0];return __sol.toCss(b.x+1,b.y+.3)})()");g.touchscreen.tap(*q);g.wait_for_timeout(500);print('pick',g.evaluate('__sol.place'));g.click('#noB');g.wait_for_timeout(100);print(g.inner_text('#noB'));g.click('#noB');g.wait_for_timeout(600)
    bp=g.evaluate('__sol.S.bp');g.evaluate("dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(400);g.click('#go');assert bp==g.evaluate('__sol.S.bp')
    # sealing test: wall attempts
    print(g.evaluate("()=>{const s=__sol,c={};for(const i of['store','bench','garage','pad'])for(let y=76;y<95;y++)for(let x=39;x<58;x++){const w=s.why(i,x,y)||'ok';c[w]=(c[w]||0)+1}const t=performance.now();for(let k=0;k<50;k++)s.why('store',40+k%15,78+k%14);return[c,((performance.now()-t)/50).toFixed(2)+'ms']}"),E)
    shot()

    assert not E,E
