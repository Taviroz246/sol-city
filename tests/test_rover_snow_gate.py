import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
U=ROOT
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[-300:]));im=[]
    def sh():g.screenshot(path='1.png');im.append(Image.open('1.png').convert('RGB').resize((390,760)))
    def ev(q):return g.evaluate("()=>{const s=__sol,S=s.S;"+q+"}")
    def at(x,y,extra=''):ev(f"S.x={x};S.y={y};s.cam.x={x};s.cam.y={y};S.o2=170;{extra}");g.wait_for_timeout(350)
    # old 0.12 save: standing up north with a rover, pole in what is now deep snow, goal 19
    g.goto(U+'tests/old/v22.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    ev("Object.assign(S,{mined:300,sales:9,cash:500,time:2200,trips:27,open:1,heater:1,bag:2,drill:3,tank:2,built:1,sown:1,charon:3,fuel:42,dr:{k:6,c:null,t:0},npole:2,poles:[{x:47.5,y:74.5,on:1},{x:30.5,y:38.5,on:1}],bs:{store:2,bench:2,pad:2,garage:1,smelt:2},bp:{smelt:[44,83]},x:21.5,y:30.3,o2:170,goal:19,st:[3,4,5,0,0,0,20,30,0,0,4,0,0,0,0,0],got:[9,9,9,1,0,0,9,9,0,0,0,0,0,0,0,0],seen:{d1:1,d2:1,d3:1,wreck:1,cave:1,f1:1,f2:1,cv:1,low:1,hill:1,hatch:1}});dispatchEvent(new Event('pagehide'))")
    g.goto(U+'index.html');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(400);print('old',ev("return[S.goal,goal.textContent,S.x,S.y,S.poles.length,S.npole,S.cash,S.charon,S.nd.length]"))
    at(21.5,59.3);print(g.inner_text('#doB'));g.tap('#doB');g.wait_for_timeout(200);sh();g.click('#sheet button');ev("S.st[10]=11");g.wait_for_timeout(200);g.tap('#doB');g.wait_for_timeout(1300);sh();g.wait_for_timeout(4700);g.click('#sheet button');g.wait_for_timeout(300);print('rv',g.inner_text('#goal'));g.tap('#rvB')
    at(28.5,33.2);sh();g.tap('#rvB');g.wait_for_timeout(200);print('need foot',ev("return[S.ride,s.need()|0,S.x,S.y]"))
    print('foot south',ev("const d=s.route((x,y)=>x===30&&y===50,30,50);return d&&d.length"))
    print('climb',ev("S.o2=1e6;s.P.path=s.route((x,y)=>Math.hypot(x-35,y-23)<1.5,35,23);let t=0;while(s.P.path&&t<60){s.tick(.05);t+=.05}S.o2=150;s.cam.x=S.x;s.cam.y=S.y;return[t.toFixed(1),S.x,S.y,s.here(),s.need()|0]"));g.wait_for_timeout(400);g.tap('#doB');g.wait_for_timeout(7600);g.click('#sheet button')
    print('ride again');at(28.5,33.2);g.tap('#rvB') if not ev("return S.ride") else 0;g.wait_for_timeout(200)
    ev("s.LV[0].ex.fill(0)");at(24.5,12.5,"for(let y=0;y<96;y++)for(let x=0;x<96;x++)if(Math.hypot(x-S.x,y-S.y)<9)s.ex[s.id(x,y)]=1");sh();print('need ride',ev("return[S.ride,s.need()|0]"));at(33.5,11.2,"for(let y=0;y<96;y++)for(let x=0;x<96;x++)if(Math.hypot(x-S.x,y-S.y)<9)s.ex[s.id(x,y)]=1");sh()
    if ev("return s.paused"):sh();g.click('#sheet button')
    at(10.5,12.2,"for(let y=0;y<96;y++)for(let x=0;x<96;x++)if(Math.hypot(x-S.x,y-S.y)<9)s.ex[s.id(x,y)]=1");
    if ev("return s.paused"):g.click('#sheet button')
    sh();ev("S.charon=0;S.map=0;const o=s.nodes.find(o=>o.k===4);s.goMine(o)");g.wait_for_timeout(6500);print('charon mined?',ev("return S.charon"));sh()
    g.click('#sheet button') if ev("return s.paused") else 0
    at(68,12.5,"for(let y=0;y<96;y++)for(let x=0;x<96;x++)if(Math.hypot(x-S.x,y-S.y)<9)s.ex[s.id(x,y)]=1");g.keyboard.down('w');g.wait_for_timeout(700);g.keyboard.up('w');g.wait_for_timeout(300);sh();print(ev("return[s.paused,S.seen.gt,doB.textContent]"));g.click('#sheet button') if ev("return s.paused") else 0
    ev("S.charon=3");g.wait_for_timeout(300);print(g.inner_text('#doB'));g.tap('#doB');g.wait_for_timeout(1900);sh();g.wait_for_timeout(1500);sh();g.wait_for_timeout(1300);sh();print(ev("return[S.map,S.charon,document.getElementById('sheet').innerText.slice(0,30)]"));g.click('#sheet button')
    g.wait_for_timeout(300);print(g.inner_text('#goal'));g.click('#goal');g.wait_for_timeout(200);sh();g.click('#sheet button')
    at(89.5,24.5,"for(let y=0;y<96;y++)for(let x=0;x<96;x++)if(Math.hypot(x-S.x,y-S.y)<9)s.ex[s.id(x,y)]=1");print(ev("return s.need()|0"));g.evaluate("dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(300);print('reload',ev("return[S.ride,S.x,S.y,S.goal,S.map]"))
    print(E);o=Image.new('RGB',(7*390,2*760));[o.paste(q,((k%7)*390,k//7*760)) for k,q in enumerate(im[:14])];o.save('b.png')
