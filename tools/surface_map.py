import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];o=sys.argv[2]
from PIL import Image,ImageDraw
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file://'+f);g.wait_for_timeout(700)
    d=g.evaluate("()=>{const s=__sol,L=s.LV?s.LV[0]:null;return L?{G:[...L.G],H:[...L.H],R:L.R?[...L.R]:[],D:[...s.DEEP],n:L.nodes.map(n=>[n.x,n.y,n.k,n.c||0]),air:[...L.air].map(v=>v>1e8?-1:Math.round(v))}:Object.keys(s)}")
    if isinstance(d,list):print(d);sys.exit()
    q=10;im=Image.new('RGB',(960,960));dr=ImageDraw.Draw(im)
    for i in range(9216):
        x,y=i%96,i//96;v=d['G'][i];c={0:(120,80,90),1:(30,30,60),2:(170,185,225),3:(255,180,70),6:(200,120,60)}.get(v,(90,90,140))
        if d['H'][i]:c=(150,110,140)
        if d['D'][i]:c=(225,235,255)
        dr.rectangle([x*q,y*q,x*q+9,y*q+9],fill=c)
    K=[(130,220,255),(255,150,60),(160,90,255),(255,255,255),(255,220,0),(0,0,0),(80,255,160),(255,80,80)]
    for x,y,k,c in d['n']:dr.ellipse([x*q+2,y*q+2,x*q+7,y*q+7],fill=K[k])
    for k in range(0,96,10):dr.text((k*q,0),str(k),fill=(255,255,0));dr.text((0,k*q),str(k),fill=(255,255,0))
    D=g.evaluate("()=>__sol.D&&['base','cave','wreck','ant','ruin','basin','crater'].map(k=>[k,__sol.D[k]&&__sol.D[k].x,__sol.D[k]&&__sol.D[k].y])")
    print(D)
    for k,x,y in D or []:
        if x:dr.text((x*q,y*q-4),k,fill=(0,255,0))
    print('deep',sum(d['D']),'snow',d['G'].count(2));im.save(o)
