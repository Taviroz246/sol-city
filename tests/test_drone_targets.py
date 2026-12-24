import pathlib
from playwright.sync_api import sync_playwright as P
U=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/index.html'
with P() as p:
    g=p.chromium.launch().new_page(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2);E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    r=g.evaluate("""()=>{const s=__sol,S=s.S,D=s.D,out={};S.built=1;S.bs.pad=2;S.sales=1;S.got[6]=S.got[0]=9;s.LV[0].ex.fill(1);S.o2=1e9;S.x=48.5;S.y=89.5;
     const near=k=>s.LV[0].nodes.filter(o=>o.k===k).sort((a,b)=>Math.hypot(a.x-D.base.x,a.y-D.base.y)-Math.hypot(b.x-D.base.x,b.y-D.base.y));
     const M=near(6);M[0].q=0;M[0].t=S.time;S.dr={k:6,c:null,t:0};
     let jump=0,bad=0,laser=0,last=null,moved=0;const step=()=>{s.tick(.03);const q=s.drPos();if(last)jump=Math.max(jump,Math.hypot(q.x-last.x,q.y-last.y)/.03);last={x:q.x,y:q.y};if(q.mine){laser++;if(!s.drGoal.q)bad++}return q};
     step();step();out.skipsEmpty=s.drGoal===M[1];
     // emptied while the drone is on its way
     let t=0;while(S.dr.t<1.2&&t++<999)step();const g1=s.drGoal;g1.q=0;g1.t=S.time;step();out.redirectInFlight=s.drGoal!==g1&&s.drGoal.q>0;
     // emptied under the laser
     t=0;while(!step().mine&&t++<9999);const g2=s.drGoal;g2.q=0;g2.t=S.time;step();out.redirectWhileMining=s.drGoal!==g2&&s.drGoal.q>0;
     const st=S.st[6];t=0;while(S.st[6]===st&&t++<9999)step();out.delivered=S.st[6]-st;
     // the patch the player works on is left alone
     const F=near(0);s.P.mine=F[0];out.leavesPlayers=s.drPick(0)!==F[0];s.P.mine=null;
     // everything known is empty: no laser on dead rock
     S.dr={k:6,c:null,t:0};s.LV[0].nodes.forEach(o=>{if(o.k===6){o.q=0;o.t=1e9}});laser=0;const s2=S.st[6];t=0;while(S.st[6]===s2&&t++<9999)step();out.laserOnEmpty=laser;out.stillPaid=S.st[6]-s2;
     out.maxSpeed=+jump.toFixed(1);out.bad=bad;s.droneMenu();return out}""")
    print(r,E);assert not E and r['skipsEmpty'] and r['redirectInFlight'] and r['redirectWhileMining'] and r['leavesPlayers'] and r['delivered']>0 and r['bad']==0 and r['laserOnEmpty']==0 and r['maxSpeed']<30
