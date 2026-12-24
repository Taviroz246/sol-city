import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
U=ROOT
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();im=[];E=[]
    def sh():g.screenshot(path='1.png');im.append(Image.open('1.png').convert('RGB').resize((390,760)))
    def ev(q):return g.evaluate("()=>{const s=__sol,S=s.S;"+q+"}")
    def ok():
        if ev("return s.paused"):g.click('#sheet .grid:last-child button')
    # save from 0.13: gate seen, map taken, rover carries cargo
    g.goto(U+'tests/old/v23.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    ev("Object.assign(S,{mined:300,sales:9,cash:500,time:2200,trips:27,open:1,heater:1,bag:2,drill:3,tank:2,built:1,sown:1,charon:3,map:1,ant:1,fuel:60,dr:{k:6,c:null,t:0},rv:{x:46.5,y:89.5,d:1},ride:0,npole:2,bs:{store:2,bench:2,pad:2,garage:2,smelt:2},bp:{smelt:[44,83]},x:48.5,y:88.5,o2:170,goal:24,st:[3,4,5,0,0,0,20,30,0,0,4,0,0,0,0,0],got:[9,9,9,1,0,0,9,9,0,0,0,0,0,0,0,0],seen:{d1:1,d2:1,d3:1,wreck:1,cave:1,f1:1,f2:1,cv:1,low:1,hill:1,hatch:1,gt:1,snow:1}});S.rc[2]=5;s.LV[0].ex.fill(1);dispatchEvent(new Event('pagehide'))")
    g.on('pageerror',lambda e:E.append(str(e)));g.goto(U+'index.html');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(1200);print('old',ev("return[S.goal,goal.textContent,S.st.length,S.rc.length,S.st[2],!!s.canGo(),doB.hidden]"))
    g.click('#goal');g.wait_for_timeout(200);sh();ok()
    ev("s.LV[0].ex.fill(0);S.ride=1;S.x=25;S.y=14.5;s.cam.x=25;s.cam.y=14.5");g.keyboard.down('d');g.wait_for_timeout(150);g.keyboard.up('d');g.wait_for_timeout(600);sh()
    ev("S.x=22.6;S.y=13.7;s.cam.x=22.6;s.cam.y=13.7;for(let y=0;y<30;y++)for(let x=10;x<36;x++)s.ex[s.id(x,y)]=1");g.wait_for_timeout(300);sh();ev("s.goMine(s.nodes.find(o=>o.k===16&&Math.hypot(o.x-22,o.y-13)<3))");
    for _ in range(40):
        g.wait_for_timeout(200)
        if ev("return s.paused"):break
    sh();ok();g.wait_for_timeout(5000);sh();print('timer',ev("return[S.au.toFixed(1),s.aurN()]"))
    ev("S.au=6.5");g.wait_for_timeout(900);sh();ev("S.au=.3");g.wait_for_timeout(700);sh();print('melted',ev("return[s.aurN(),S.rc.join()]"))
    ev("S.rc[16]=6;S.au=20;S.x=48.5;S.y=89.5;s.cam.x=48.5;s.cam.y=88");g.wait_for_timeout(1500);print('home',ev("return[S.st[16],goal.textContent,s.freeAll()[16]]"));ev("s.smeltMenu()");g.wait_for_timeout(200);sh();g.click('#smG [data-m="16"]');ev("s.close();for(let i=0;i<900;i++)s.smelting?s.smelting(.05):s.tick(.05)");print('bars',ev("return[S.st[16],S.st[24],goal.textContent,s.freeAll()[24]]"))
    ev("S.st[24]=6;S.st[16]=0;s.shop()");g.wait_for_timeout(150);sh();ev("s.benchMenu()");g.wait_for_timeout(150);sh();g.click('[data-w="eng"]');g.wait_for_timeout(300);sh();ok();g.wait_for_timeout(1300);sh();print('eng',ev("return[S.eng,S.st[24],goal.textContent,s.canGo(),doB.textContent]"))
    print(E);o=Image.new('RGB',(6*390,2*760));[o.paste(q,((k%6)*390,k//6*760)) for k,q in enumerate(im[:12])];o.save('d.png')
