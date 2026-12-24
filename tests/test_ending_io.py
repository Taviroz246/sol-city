import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch();E=[];im=[]
    def new(w,h):
        c=b.new_context(reduced_motion='reduce',viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);g=c.new_page();g.on('pageerror',lambda e:E.append(str(e)));g.goto(ROOT+'index.html');g.wait_for_timeout(400);g.click('#go');g.click('#sheet button');return g
    def sh(g,w=390,h=760):g.screenshot(path='1.png');im.append(Image.open('1.png').convert('RGB').resize((w,h)))
    g=new(390,760);g.evaluate("()=>{const S=__sol.S;Object.assign(S,{mined:300,sales:9,time:2200,map:1,eng:1,ant:1,charon:3,heater:1,open:1,fuel:60,sown:1,bs:{store:2,smelt:2,garage:2,bench:2},rv:{x:46.5,y:89.5,d:1},x:48.5,y:88.5,goal:25});S.seen.wreck=S.seen.gt=S.seen.cave=S.seen.f1=S.seen.f2=1}");g.wait_for_timeout(500);g.evaluate("window.d=performance.now()");g.tap('#doB');g.wait_for_timeout(150);g.click('#sheet button:has-text("Lift off")')
    for t in(8800,3000,1900,2700):g.wait_for_timeout(t);sh(g)
    print('buttons',g.evaluate("[document.getElementById('io').hidden,__sol.S.won,__sol.S.goal]"));g.tap('#ioA');g.wait_for_timeout(300);sh(g);g.click('#sheet .grid:last-child button:last-child');g.wait_for_timeout(200);print('still io',g.evaluate("[!!__sol.scn,document.getElementById('io').hidden]"));g.tap('#ioB');g.wait_for_timeout(600);sh(g);print('back',g.evaluate("[__sol.scn,goal.textContent,doB.textContent,document.getElementById('hud').offsetWidth]"));g.reload();g.wait_for_timeout(400);g.click('#go');g.wait_for_timeout(300);print('reload',g.evaluate("[__sol.S.won,document.getElementById('io').hidden,goal.textContent]"))
    ex=[]
    for w,h in((1024,768),(820,1180),(375,600)):
        g=new(w,h);g.click('#menuB');g.click('summary');g.click('#mL button:has-text("Io screen")');g.wait_for_timeout(300)
        if g.evaluate("__sol.paused"):g.evaluate("__sol.close()")
        g.wait_for_timeout(4800);g.screenshot(path='1.png');ex.append(Image.open('1.png').convert('RGB').resize((w*760//h,760)))
    print(E);im+=ex;o=Image.new('RGB',(sum(i.width for i in im[:6]),760*2));x=0
    for i in im[:6]:o.paste(i,(x,0));x+=i.width
    x=0
    for i in ex:o.paste(i,(x,760));x+=i.width
    o.save('e.png')
