import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
from PIL import Image
U=ROOT
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[-300:]));im=[]
    sh=lambda:(g.screenshot(path='1.png'),im.append(Image.open('1.png').convert('RGB').resize((390,760))))
    # an old 0.9.9 save, past the point where the new goal sits
    g.goto(U+'tests/old/v19.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    g.evaluate("()=>{Object.assign(__sol.S,{mined:9,sales:9,cash:340,st:[13,9,2,0,0,0,26,9],got:[30,30,4,0,0,0,30,20],goal:15,open:1,heater:1,bag:1,drill:2,tank:2,built:1,dr:{k:1,c:null,t:0},npole:1,poles:[],bs:{store:2,bench:2,pad:2,garage:1},bp:{},seen:{d1:1,d2:1,d3:1,wreck:1,cave:1,hill:1,f1:1,low:1,cv:1},x:48.5,y:88.5,o2:150});dispatchEvent(new Event('pagehide'))}")
    g.goto(U+'index.html');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(500);print('goal',g.evaluate("[__sol.S.goal,document.getElementById('goal').textContent]"))
    g.tap('#goal');g.wait_for_timeout(200);sh();g.click('#sheet button')
    g.click('#shopB');g.wait_for_timeout(150);g.click('#hub button:has-text("Workshop")');g.wait_for_timeout(200);sh();g.click('[data-w="smelt"]');g.wait_for_timeout(200);print('paid',g.evaluate("[__sol.S.cash,__sol.S.st[7],__sol.S.sown]"));g.click('#sheet button:has-text("Place it now")');g.wait_for_timeout(1200);sh();print(g.evaluate("[__sol.place.x,__sol.place.y,document.getElementById('goal').textContent]"))
    g.click('#putB');g.wait_for_timeout(9000);sh();print('run',g.evaluate("[__sol.S.fuel,__sol.S.st[6],__sol.S.sm.q.length,__sol.belts().n]"))
    g.click('#shopB');g.wait_for_timeout(150);g.click('#hub button:has-text("Smelter")');g.wait_for_timeout(200);sh()
    g.click('[data-m="1"]');g.wait_for_timeout(100);g.click('#sheet .grid:last-child button:last-child');cash=g.evaluate('__sol.S.cash');st=g.evaluate('__sol.S.st[1]')
    # simulate: move on, and run in the cave
    print('sell',cash,st,g.evaluate("()=>{const s=__sol;for(let i=0;i<1200;i++)s.tick(.05);return[s.S.cash,s.S.st[1],s.S.fuel]}"))
    print('cave',g.evaluate("()=>{const s=__sol;s.S.sm.m='fuel';s.S.st[6]=200;s.S.o2=1e9;s.setLv(1);s.S.x=48.5;s.S.y=83.5;const f=s.S.fuel,b=s.belts();let t=0;while(s.S.fuel<60&&t<1200&&!s.paused){s.S.o2=1e6;s.tick(.05);t+=.05}return[f,s.S.fuel,Math.round(t),'s for',60-f,'pace',s.pace(b),'left',s.S.st[6],s.S.goal]}"))
    g.evaluate("__sol.setLv(0);__sol.S.x=48.5;__sol.S.y=88.5;__sol.S.o2=100");g.wait_for_timeout(300);g.evaluate("dispatchEvent(new Event('pagehide'))");g.goto(U+'index.html');g.wait_for_timeout(300);print('reload',g.evaluate("[__sol.S.fuel,JSON.stringify(__sol.S.sm),JSON.stringify(__sol.S.bp)]"))
    print('spots',g.evaluate("()=>{const s=__sol,c={};let mn=99,mx=0;for(let y=76;y<95;y++)for(let x=39;x<58;x++){const w=s.why('smelt',x,y)||'ok';c[w]=(c[w]||0)+1;if(w==='ok'){const n=s.belts({i:'smelt',x,y}).n;mn=Math.min(mn,n);mx=Math.max(mx,n)}}return JSON.stringify([c,mn,mx,s.pace({n:mn}),s.pace({n:mx})])}"),E)
    o=Image.new('RGB',(5*390,760));[o.paste(q,(k*390,0)) for k,q in enumerate(im)];o.save('a.png')
