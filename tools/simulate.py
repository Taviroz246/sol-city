import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
import sys,json
from playwright.sync_api import sync_playwright as P
INIT="""(()=>{const st=window.setTimeout.bind(window),ct=window.clearTimeout.bind(window),q=new Map;let n=1e6,now=0;window.setTimeout=(f,ms=0,...a)=>{if(!window.__virt)return st(f,ms,...a);q.set(++n,{f,t:now+ms});return n};window.clearTimeout=i=>{q.delete(i);ct(i)};window.__adv=d=>{now+=d;for(const[i,o]of[...q])if(o.t<=now){q.delete(i);o.f()}}})()"""
opts=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
with P() as p:
    g=p.chromium.launch().new_context(reduced_motion='reduce',viewport={'width':390,'height':760}).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[-300:]));g.add_init_script(INIT);g.set_default_timeout(0)
    g.goto(ROOT+'index.html');g.wait_for_timeout(300);g.click('#go');g.click('#sheet button')
    r=g.evaluate(open(pathlib.Path(__file__).with_name('bot.js')).read(),opts);json.dump(r,open(f"sim_{opts.get('n','a')}.json",'w'))
    for t,x in r.pop('out'):print(f'{t:5}  {x}')
    r.pop('ev');print(json.dumps(r)[:1500]);print(E)
