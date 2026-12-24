import pathlib,threading,http.server,functools
from playwright.sync_api import sync_playwright as P
R=pathlib.Path(__file__).resolve().parents[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start()
with P() as p:
    g=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']).new_page(reduced_motion='reduce',viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(300);g.click('#sheet button')
    q="()=>__sol.band.map(b=>b&&b.ok?[+b.g.gain.value.toFixed(3),b.src.buffer.duration-b.src.loopEnd>.5]:null)"
    g.wait_for_function("()=>__sol.band[0]&&__sol.band[0].ok",timeout=15000);g.wait_for_timeout(4500);a=g.evaluate(q);print('surface',a);assert a[0][0]>.17 and a[0][1]
    g.evaluate("()=>{__sol.setLv(1);__sol.S.lv=1;__sol.wake()}");g.wait_for_function("()=>__sol.band[1]&&__sol.band[1].ok",timeout=15000);g.wait_for_timeout(4500);a=g.evaluate(q);print('cave',a);assert a[1][0]>.17 and a[0][0]<.02 and a[1][1]
    g.click('#menuB');g.screenshot(path='1.png');g.click('#mM');g.wait_for_timeout(4000);a=g.evaluate(q);print('off',a,g.inner_text('#mM'));assert a[1][0]<.02
    # level against the drill, both before the master volume
    print('music rms',g.evaluate("()=>__sol.band.map(b=>{const d=b.src.buffer.getChannelData(0);let s=0;for(const v of d)s+=v*v;return+(Math.sqrt(s/d.length)*__sol.D.music).toFixed(4)})"),E);assert not E
