import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    g=p.chromium.launch().new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));im=[]
    sh=lambda:(g.screenshot(path='1.png'),im.append(Image.open('1.png').convert('RGB').resize((390,760))))
    g.goto(ROOT+'index.html');g.wait_for_timeout(400);g.click('#go');g.click('#sheet button')
    st="(h)=>{Object.assign(__sol.S,{mined:9,sales:9,cash:30,goal:11,lv:0,open:0,heater:h,npole:1,bs:{store:2,bench:2},seen:{d1:1,cave:1,hill:1},x:51.5,y:46.9,o2:90,bag:1});for(let i=0;i<9216;i++)__sol.LV[0].ex[i]=1;__sol.cam.x=51.5;__sol.cam.y=47}"
    g.evaluate(st,0);g.wait_for_timeout(500);sh();print('no heater',g.evaluate("[heatB.hidden,heatB.disabled,heatB.textContent]"))
    g.evaluate(st,1);g.wait_for_timeout(500);sh()
    g.keyboard.down('w');g.wait_for_timeout(700);g.keyboard.up('w');sh();print('push starts it?',g.evaluate('!!__sol.melt'))
    g.tap('#heatB');g.wait_for_timeout(300);print('button',g.evaluate('!!__sol.melt'),g.evaluate("[heatB.hidden,poleB.hidden]"));g.wait_for_timeout(2700);sh()
    g.wait_for_function('!__sol.melt');g.wait_for_timeout(500);print('open',g.evaluate('__sol.S.open'),'button gone',g.evaluate('heatB.hidden'))
    g.evaluate(st,1);g.evaluate("__sol.S.y=49.5;__sol.S.npole=0");g.wait_for_timeout(400);g.touchscreen.tap(*g.evaluate('__sol.toCss(51.5,43.8)'));g.wait_for_timeout(1500);print('tap on ice',g.evaluate('!!__sol.melt'));g.wait_for_function('!__sol.melt')
    g.evaluate(st,1);g.keyboard.press('e');g.wait_for_timeout(200);print('E key',g.evaluate('!!__sol.melt'))
    g.evaluate("__sol.S.x=48.5;__sol.S.y=88.5");print(E)
    o=Image.new('RGB',(4*390,760));[o.paste(q,(k*390,0)) for k,q in enumerate(im)];o.save('a.png')
