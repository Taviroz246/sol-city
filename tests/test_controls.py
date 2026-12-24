import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
import asyncio
from playwright.async_api import async_playwright as A
async def main():
 async with A() as p:
  b=await p.chromium.launch();c=await b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True)
  g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
  # an old v1 save, tap control, must survive and move to the joystick
  await g.goto(ROOT+'tests/old/v1.html');await g.wait_for_timeout(300);await g.click('#go');await g.click('#sheet button');await g.evaluate("__sol.S.bs={store:2};__sol.S.bp={};__sol.S.cash=77;__sol.S.bag=1;__sol.S.sales=2;dispatchEvent(new Event('pagehide'))")
  await g.goto(ROOT+'index.html');await g.wait_for_timeout(300);print('old save',await g.evaluate('[__sol.S.cash,__sol.S.bag,__sol.S.joy]'));await g.click('#go');await g.wait_for_timeout(200)
  if await g.is_visible('#sheet button'):await g.click('#sheet button')
  # latency: thumb down, small slide -> moving within?
  await g.mouse.move(195,560);await g.mouse.down();y=await g.evaluate('__sol.S.y');await g.mouse.move(195,569)
  print('ms to move',await g.evaluate('(y)=>new Promise(r=>{const t=performance.now(),f=()=>Math.abs(__sol.S.y-y)>.01?r(Math.round(performance.now()-t)):requestAnimationFrame(f);f()})',y))
  await g.wait_for_timeout(300);await g.mouse.up()
  # walk beside an ore, idle -> auto mine; leave midway, come back keeps progress
  await g.evaluate('''()=>{const s=__sol,n=s.nodes.find(n=>!n.k&&n.q);s.S.x=n.x+.5;s.S.y=n.y+1.75;s.cam.x=s.S.x;s.cam.y=s.S.y}''');await g.wait_for_timeout(1000);print('auto mine',await g.evaluate('[!!__sol.P.mine,__sol.P.mt.toFixed(2)]'));await g.screenshot(path='1.png')
  await g.mouse.move(195,600);await g.mouse.down();await g.mouse.move(150,600);await g.wait_for_timeout(120);print('stops when moving',await g.evaluate('!__sol.P.mine'));await g.mouse.up();await g.wait_for_timeout(200);print('kept',await g.evaluate('[!!__sol.P.mine,__sol.P.mt.toFixed(2)]'))
  await g.wait_for_timeout(5000);print('ore',await g.evaluate('__sol.S.ore'))
  # lost pointerup must not freeze control
  await g.evaluate('''()=>{const c=document.getElementById('c'),e=(t,i,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:i,clientX:x,clientY:y,bubbles:true}));e('pointerdown',7,100,500);e('pointerdown',8,200,500);e('pointermove',8,240,500);window.__e=e}''');x=await g.evaluate('__sol.S.x');await g.wait_for_timeout(300);print('new finger wins',await g.evaluate('__sol.S.x')!=x);await g.evaluate("__e('pointerup',8,240,500)")
  # stuck test: push 8 directions from many spots, old vs new
  js='''()=>{const s=__sol;let st=0,n=0;const K=['w','a','s','d'];return null}'''
  # tap mode still works
  await g.click('#menuB');await g.click('#mJ');await g.screenshot(path='2.png');await g.click('text=Keep playing');await g.evaluate('__sol.S.x=48.5;__sol.S.y=88;__sol.cam.x=48.5;__sol.cam.y=88;0');await g.wait_for_timeout(200)
  xy=await g.evaluate('__sol.toCss(51.5,87.5)');await g.touchscreen.tap(*xy);await g.wait_for_timeout(1300);print('tap walk',await g.evaluate('[__sol.S.x,__sol.S.y]'));await g.screenshot(path='3.png');print('ERR',E)
asyncio.run(main())
