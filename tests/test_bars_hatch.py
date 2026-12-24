import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
U=ROOT
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[-300:]));im=[]
    sh=lambda:(g.screenshot(path='1.png'),im.append(Image.open('1.png').convert('RGB').resize((390,760))))
    base="mined:9,sales:9,cash:500,open:1,heater:1,bag:1,drill:2,tank:2,built:1,sown:1,dr:{k:1,c:null,t:0},npole:1,poles:[],bs:{store:2,bench:2,pad:2,garage:1,smelt:2},x:48.5,y:88.5,o2:150"
    # old 0.10 saves: one that has been to floor 2, one that has not; and one that owns drill 4
    for nm,ex in(('f2',"goal:18,bp:{smelt:[44,83]},st:[3,4,5,0,0,0,20,30],got:[9,9,9,1,0,0,9,9],seen:{d1:1,d2:1,d3:1,wreck:1,cave:1,f1:1,f2:1,cv:1,low:1},drill:3"),('f1',"goal:16,bp:{smelt:[44,83]},st:[3,4,15,0,0,0,20,30],got:[9,9,9,0,0,0,9,9],seen:{d1:1,d2:1,d3:1,wreck:1,cave:1,f1:1,cv:1,low:1}")):
        g.goto(U+'tests/old/v20.html');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(200)
        if g.is_visible('#sheet button'):g.click('#sheet button')
        g.evaluate("()=>{Object.assign(__sol.S,{%s,%s});dispatchEvent(new Event('pagehide'))}"%(base,ex));g.goto(U+'index.html');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(500)
        print(nm,g.evaluate("[__sol.S.goal,document.getElementById('goal').textContent,__sol.S.st.length,__sol.S.seen.hatch,__sol.S.cash]"))
    # bars: smelt meteor into the store, then buy drill 4
    g.click('#shopB');g.wait_for_timeout(150);g.click('#hub button:has-text("Smelter")');g.wait_for_timeout(200);sh();g.click('[data-m="7"]');g.wait_for_timeout(100);sh();g.click('#sheet .grid:last-child button:last-child');g.wait_for_timeout(6500);sh()
    print('bars',g.evaluate("()=>{const s=__sol;const c=s.S.cash;for(let i=0;i<3000;i++){s.S.o2=150;s.tick(.05)}return[s.S.st[7],s.S.st[15],s.S.cash-c,s.keepFor(15),s.keepFor(7).l,s.freeAll()[7]]}"))
    g.evaluate("__sol.toolMenu()");g.wait_for_timeout(150);sh();g.click('#u1');print('drill',g.evaluate("[__sol.S.drill,__sol.S.cash,__sol.S.st[15]]"));g.evaluate("__sol.sellMenu()");g.wait_for_timeout(150);sh();g.click('#sheet .grid:last-child button:last-child')
    # the hatch
    g.evaluate("()=>{const s=__sol;s.setLv(1);s.S.x=60.5;s.S.y=30.5;s.S.o2=170;s.cam.x=60;s.cam.y=30;for(let i=0;i<9216;i++)s.ex[i]=1}");g.wait_for_timeout(600);sh();print('btn',g.evaluate("[hatchB.hidden,hatchB.textContent]"));g.tap('#hatchB');g.wait_for_timeout(150);sh();g.click('#sheet button');print(g.evaluate("document.getElementById('goal').textContent"))
    for i in(0,1):
        print('key',g.evaluate("""(i)=>{const s=__sol,m=s.LV[1].lm.find(o=>o.k===s.KEYS[i].k);s.S.o2=1e6;s.S.x=48.5;s.S.y=83.4;s.nodes.forEach(o=>0);s.P.path=s.route((x,y)=>Math.hypot(x+.5-m.x-1,y+.5-m.y-1.3)<1.7,m.x,m.y);let t=0;while(!s.paused&&t<60){s.tick(.05);t+=.05}return[t.toFixed(1),s.S.seen.key1,s.S.seen.key2]}""",i));g.evaluate("__sol.S.o2=150;__sol.cam.x=__sol.S.x;__sol.cam.y=__sol.S.y");g.wait_for_timeout(150);(sh() if i==0 else 0);g.click('#sheet button')
    g.evaluate("()=>{const s=__sol;s.S.x=60.5;s.S.y=30.5;s.cam.x=60;s.cam.y=30}");g.wait_for_timeout(400);print(g.evaluate("hatchB.textContent"));g.keyboard.down('w');g.wait_for_timeout(500);g.keyboard.up('w');print('push only',g.evaluate("[__sol.S.lv,__sol.S.seen.hatch]"));g.tap('#hatchB');g.wait_for_timeout(1300);sh();g.touchscreen.tap(*g.evaluate('__sol.toCss(60.5,28.5)'));g.wait_for_timeout(2500);print('down',g.evaluate("[__sol.S.lv,document.getElementById('goal').textContent]"))
    print('placement',g.evaluate("()=>{const s=__sol,S=s.S;s.setLv(0);S.x=48.5;S.y=88.5;S.bs={store:2,bench:2,pad:2,garage:1};S.bp={};s.startPlace('smelt');let bad=0,n=0;const o=[s.place.x,s.place.y,s.belts(s.place)&&s.belts(s.place).n];s.endPlace(false);for(let y=76;y<95;y++)for(let x=39;x<58;x++)if(!s.why('smelt',x,y)){n++;const b=s.belts({i:'smelt',x,y});if(!b||!b.c)bad++}return[...o,n,bad]}"),E)
    o=Image.new('RGB',(5*390,1520));[o.paste(q,((k%5)*390,k//5*760)) for k,q in enumerate(im)];o.save('a.png')
