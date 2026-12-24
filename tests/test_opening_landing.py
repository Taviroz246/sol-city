"""With motion on: the title film ends with a Start button, Start lands the ship, the astronaut walks out, then the intro."""
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1].as_uri()+'/'
from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':760});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(ROOT+'index.html');ev=lambda q:g.evaluate('()=>{'+q+'}')
    g.wait_for_timeout(900);assert float(ev("return getComputedStyle(document.querySelector('#title .b')).opacity"))<.05
    g.mouse.click(200,300);g.wait_for_timeout(900);L=ev("return [...document.querySelectorAll('#title h1 i')].map(e=>+e.style.opacity)");assert 0<sum(L)<7,('letters come one by one',L)
    g.mouse.click(200,300);g.wait_for_timeout(1300);assert ev("return [...document.querySelectorAll('#title h1 i')].every(e=>e.style.opacity=='1')");assert float(ev("return getComputedStyle(document.querySelector('#title .b')).opacity"))>.9,'a tap skips to the end'
    g.click('#go');g.wait_for_timeout(1900);assert ev("return __sol.scn&&__sol.scn.k")=='down';assert g.is_hidden('#sheet h2')
    g.wait_for_selector('#sheet h2:visible',timeout=15000);assert ev("return __sol.scn")is None and not ev("return document.body.classList.contains('cine')")
    y=ev("return __sol.S.y");g.click('#sheet button');g.keyboard.down('ArrowDown');g.wait_for_timeout(500);g.keyboard.up('ArrowDown');assert ev("return __sol.S.y")>y+.5
    # a returning player goes straight in
    ev("__sol.S.time=50;dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(300);g.mouse.click(200,300);g.wait_for_timeout(200);g.mouse.click(200,300);g.wait_for_timeout(900);assert g.inner_text('#go')=='Continue';g.click('#go');g.wait_for_timeout(300);assert ev("return __sol.scn")is None and g.is_hidden('#title') and not ev("return __sol.paused")
    assert not E,E;print('ok')
