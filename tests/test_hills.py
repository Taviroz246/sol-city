import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[-200:]));n=[0]
    def shot():n[0]+=1;g.screenshot(path=f'{n[0]}.png')
    g.goto(ROOT+'index.html');g.wait_for_timeout(600);g.click('#go');g.click('#sheet button')
    g.evaluate("Object.assign(__sol.S,{mined:9,sales:9,bag:1,drill:1,cash:300,goal:8,bs:{store:2,bench:2},seen:{d1:1,cave:1}});0")
    at="([x,y])=>{const s=__sol;s.S.o2=90;s.S.x=x;s.S.y=y;s.cam.x=x;s.cam.y=y}"
    def drag(dx,dy,ms):
        g.mouse.move(195,560);g.mouse.down();g.mouse.move(195+dx,560+dy,steps=3);g.wait_for_timeout(ms);g.mouse.up()
    # up the ramp of the east hill, then off the south edge, then off a side
    g.evaluate(at,[76,81.4]);drag(0,-45,1000);print('climb',g.evaluate('[__sol.S.x.toFixed(1),__sol.S.y.toFixed(1),__sol.here(),__sol.S.seen.hill]'));g.wait_for_timeout(200);shot()
    g.evaluate(at,[73.5,78.5]);g.mouse.move(195,560);g.mouse.down();g.mouse.move(195,605,steps=3);ok=0
    for i in range(60):
        g.wait_for_timeout(16)
        if g.evaluate('__sol.P.hop&&__sol.P.hop.t>.35'):shot();ok=1;break
    g.wait_for_timeout(500);g.mouse.up();print('hop S',ok,g.evaluate('[__sol.S.x.toFixed(1),__sol.S.y.toFixed(1),__sol.here(),__sol.S.hops]'))
    # cannot climb a cliff or a side
    print('no climb',g.evaluate("""()=>{const s=__sol,N=96,ev=(t,k)=>dispatchEvent(new KeyboardEvent(t,{key:k}));let up=0,n=0,stuck=0;s.S.seen.hill=1;s.S.seen.cave=1;s.S.seen.wreck=1;s.S.seen.snow=1;['h0','h1','h2','d1','d2','d3'].forEach(k=>s.S.seen[k]=1);s.nodes.forEach(o=>o.q=0);const L=s.LV[0];
      for(let y=20;y<93;y++)for(let x=3;x<92;x++){if(L.G[s.id(x,y)]&1||s.home[s.id(x,y)]>1e8)continue;const h=s.lvlOf(L,x,y),near=[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>s.lvlOf(L,x+a,y+b)!==h||L.G[s.id(x+a,y+b)]===5);if(!near)continue;for(const[k,a,b]of[['w',0,-1],['s',0,1],['a',-1,0],['d',1,0]]){s.P.hop=null;s.S.x=x+.5;s.S.y=y+.5;s.S.o2=90;ev('keydown',k);let last=h,bad=0;for(let i=0;i<24;i++){s.tick(.05);const q=s.here();if(q===1&&last===0)bad=1;last=q}ev('keyup',k);for(let i=0;i<10;i++)s.tick(.05);n++;up+=bad;const X=Math.floor(s.S.x),Y=Math.floor(s.S.y);if(s.solid(X,Y)||s.home[s.id(X,Y)]>1e8)stuck++}}return{tries:n,climbedCliff:up,stuck,hops:s.S.hops}}"""))
    g.evaluate("__sol.nodes.forEach(o=>o.q=o.m)")
    print('path',g.evaluate("()=>{const s=__sol,b=s.LV[0].box[0];s.S.x=48.5;s.S.y=88.5;s.S.o2=9e3;delete s.S.seen.h0;s.P.path=s.route((x,y)=>x===b.x&&y===b.y,b.x,b.y);const len=s.P.path.length;let t=0;while((s.P.path||s.P.hop)&&t<90&&!s.paused){s.tick(.05);t+=.05}return[len,t.toFixed(1),s.S.x,s.S.y,b.x,b.y,s.S.seen.h0,s.here()]}"))
    g.wait_for_timeout(200);shot();g.click('#sheet .grid:last-child button');print('back',g.evaluate("()=>{const s=__sol,h0=s.S.hops||0;s.S.o2=9e3;const nd=s.need();s.P.path=s.route((x,y)=>x===48&&y===88,48,88);let t=0;while((s.P.path||s.P.hop)&&t<90){s.tick(.05);t+=.05;if(s.inBase())break}return['need',nd.toFixed(1),'took',t.toFixed(1),'hops',s.S.hops-h0]}"))
    g.evaluate("__sol.S.o2=90;for(let i=0;i<9216;i++)__sol.LV[0].ex[i]=1;__sol.S.x=48.5;__sol.S.y=88.5;__sol.startPlace(null)");g.wait_for_timeout(900);shot()
    print('on hill',g.evaluate("()=>{const s=__sol,c={},o=[];for(let y=76;y<95;y++)for(let x=39;x<58;x++){const w=s.why('store',x,y)||('ok lvl'+s.lvlOf(s.LV[0],x,y));c[w]=(c[w]||0)+1;if(w==='ok lvl1')o.push([x,y])}return[c,o[0]]}"))
    print(E)
