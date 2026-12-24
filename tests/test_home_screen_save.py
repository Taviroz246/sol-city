import pathlib,threading,http.server,functools,json
from playwright.sync_api import sync_playwright as P
R=pathlib.Path(__file__).resolve().parents[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://localhost:{srv.server_port}/'
with P() as p:
    b=p.chromium.launch();E=[]
    def new():
        c=b.new_context(reduced_motion='reduce',viewport={'width':390,'height':760},device_scale_factor=2);g=c.new_page();g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.click('#go');g.wait_for_timeout(100);g.click('#sheet button');return c,g
    a,g=new();g.evaluate("()=>{const S=__sol.S;S.cash=777;S.time=1234;S.x=44.5;S.y=80.5;S.seen.s0=1;S.log.push([5,'é tes'])}")
    code=g.evaluate("()=>{const t=[];navigator.clipboard.writeText=async x=>{t.push(x)};window.T=t}")or None
    g.click('#menuB');g.click('#sheet button:has-text("Move save")');g.click('#sheet button:has-text("Copy code")');g.wait_for_timeout(100);code=g.evaluate('T[0]');assert code.startswith('SOLCITY1:');print(len(code),g.inner_text('#svM'));g.screenshot(path='1.png')
    c2,h=new();h.click('#menuB');h.click('#sheet button:has-text("Move save")');u=h.locator('#sheet button:has-text("Use code")')
    u.click();print(h.inner_text('#svM'));h.fill('#svC',code[:200]);u.click();assert 'incomplete' in h.inner_text('#svM')
    h.fill('#svC',code[:300]+'\n'+code[300:]);u.click();print(h.inner_text('#svM'));h.click('#sheet button:has-text("Overwrite")');h.wait_for_timeout(300)
    q="()=>{const S=__sol.S;return[S.cash,S.x,S.y,S.seen.s0,S.log.at(-1)[1],__sol.paused]}";r=h.evaluate(q);print(r);assert r[0]==777 and r[4]=='é tes' and not r[5]
    h.evaluate("dispatchEvent(new Event('pagehide'))");h.reload();h.wait_for_timeout(300);h.click('#go');h.wait_for_timeout(200);assert h.evaluate(q)[0]==777
    # offline copy, and other games' caches stay
    h.evaluate("async()=>{await caches.open('starlode-x');await caches.open('solcity-old');await navigator.serviceWorker.register('sw.js');await navigator.serviceWorker.ready}");h.wait_for_timeout(800);k=h.evaluate("caches.keys()");print(k);assert 'starlode-x' in k and 'solcity-old' not in k
    h.reload();h.wait_for_timeout(500);c2.set_offline(True);h.reload();h.wait_for_timeout(500);h.click('#go');assert h.evaluate(q)[0]==777;print('offline ok',E);assert not E
    m=json.loads((R/'manifest.webmanifest').read_text());assert all((R/i['src']).exists() for i in m['icons'])
