import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
U=ROOT
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[-250:]));im=[]
    sh=lambda:(g.screenshot(path='1.png'),im.append(Image.open('1.png').convert('RGB').resize((390,760))))
    # old save, standing in the cave where a landmark now is
    g.goto(U+'index.html');lm=None
    g.wait_for_timeout(300);lm=g.evaluate("(m=>[m.x,m.y])(__sol.LV[1].lm.find(m=>m.k==='e'))")
    g.goto(U+'tests/old/v16.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    g.evaluate("([x,y])=>{Object.assign(__sol.S,{mined:9,sales:9,cash:300,st:[3,4,5,0,0,0,1,1],goal:14,open:1,heater:1,bag:1,drill:2,tank:2,bs:{store:2,bench:2},seen:{d1:1,cave:1,hill:1,f1:1,low:1},o2:150});__sol.setLv(1);__sol.S.x=x+.5;__sol.S.y=y+.5;dispatchEvent(new Event('pagehide'))}",lm)
    g.goto(U+'index.html');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(500);print('old save',g.evaluate("JSON.stringify([__sol.S.cash,__sol.S.st,__sol.S.lv,__sol.S.x,__sol.S.y,__sol.S.nfl,__sol.S.fl])"))
    print('btn',g.evaluate("[flareB.hidden,flareB.textContent]"))
    g.tap('#flareB');g.wait_for_timeout(300);print('placed',g.evaluate("[__sol.S.fl.length,flareB.textContent]"))
    for i in range(6):g.evaluate("(i)=>{const s=__sol,t=[[44,62],[36,74],[60,74]][i%3];s.S.x=t[0]+.5;s.S.y=t[1]+.5}",i);g.wait_for_timeout(200);(g.evaluate("!flareB.hidden&&flareB.textContent.startsWith('Drop')") and g.tap('#flareB'));g.wait_for_timeout(120)
    print('max',g.evaluate("[__sol.S.fl.length,flareB.hidden,flareB.textContent]"))
    # a flare and a landmark seen from the dark
    g.evaluate("()=>{const s=__sol;s.S.fl=[{l:1,x:40.5,y:71}];for(let i=0;i<9216;i++)s.ex[i]=1;s.S.x=43.5;s.S.y=66.5;s.cam.x=43.5;s.cam.y=66.5;s.S.o2=150}");g.wait_for_timeout(600);sh()
    # arrow: hidden while fine, shown in an emergency
    g.evaluate("__sol.S.o2=8;__sol.S.seen.lowc=0");g.wait_for_timeout(500);sh();print('need',g.evaluate('__sol.need()'))
    g.evaluate("__sol.S.o2=150;__sol.S.fl=[];__sol.S.x=48.5;__sol.S.y=83.4;__sol.S.seen.cv=0;__sol.setLv(0);__sol.S.x=51.5;__sol.S.y=46.8");g.keyboard.down('w');g.wait_for_timeout(1500);g.keyboard.up('w');sh();print('intro',g.evaluate("document.getElementById('sheet').innerText.slice(0,60)"));g.click('#sheet button')
    g.evaluate("__sol.setLv(0);__sol.S.x=48.5;__sol.S.y=88.5;__sol.toolMenu()");g.wait_for_timeout(200);sh();g.click('#uF');print('buy',g.evaluate("[__sol.S.nfl,__sol.S.cash]"))
    g.evaluate("dispatchEvent(new Event('pagehide'))");g.goto(U+'index.html');g.wait_for_timeout(300);print('reload',g.evaluate("[__sol.S.nfl]"),E)
    for f in('v16','index'):
        h=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=3).new_page();h.goto(U+('tests/old/' if f!='index' else '')+f+'.html');h.wait_for_timeout(400);h.click('#go');h.click('#sheet button');h.evaluate("Object.assign(__sol.S,{sales:9,mined:9,o2:200,tank:3,seen:{cv:1,f1:1}});__sol.setLv(1);__sol.S.x=44.5;__sol.S.y=62.5;__sol.nodes.forEach(o=>o.q=0);for(let i=0;i<9216;i++)__sol.ex[i]=1;__sol.S.fl&&(__sol.S.fl=[{l:1,x:42,y:60},{l:1,x:46,y:66}])");h.wait_for_timeout(1200)
        print('fps',f,h.evaluate("()=>new Promise(r=>{let n=0,t=performance.now();const q=()=>{n++;performance.now()-t<2000?requestAnimationFrame(q):r(n/2)};q()})"));h.close()
    o=Image.new('RGB',(4*390,760));[o.paste(q,(k*390,0)) for k,q in enumerate(im)];o.save('c.png')
