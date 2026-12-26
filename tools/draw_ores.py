# six proposals in the hand of Boss's Frost Iron: dark outline, three steps of light from the top left, a shape of its own for each
from PIL import Image,ImageDraw,ImageFont
import math
W,H=36,40;OL='#121230';SS=8
def poly(p):
    i=Image.new('1',(W*SS,H*SS));ImageDraw.Draw(i).polygon([(x*SS,y*SS) for x,y in p],fill=1);return {(x,y) for x in range(W) for y in range(H) if i.getpixel((x*SS+4,y*SS+4))}
def ell(cx,cy,a,b):return {(x,y) for x in range(W) for y in range(H) if ((x+.5-cx)/a)**2+((y+.5-cy)/b)**2<=1}
N4=((1,0),(-1,0),(0,1),(0,-1));ring=lambda s:{(x+a,y+b) for x,y in s for a,b in N4 if 0<=x+a<W and 0<=y+b<H}-s
class Art:
    def __init__(s):s.g={}
    def put(s,px,f,line=OL):
        if line:
            for p in ring(px):s.g[p]=line
        for p in px:s.g[p]=f(*p) if callable(f) else f
    def img(s):
        i=Image.new('RGBA',(W,H))
        for x in range(6,33):
            for y in range(34,38):i.putpixel((x,y),(0,0,0,90))
        for (x,y),c in s.g.items():
            if 0<=x<W and 0<=y<H:i.putpixel((x,y),tuple(bytes.fromhex(c[1:]))+(255,))
        return i
def lit(px,c,k=1):   # diagonal light like the Frost Iron chunks
    xs=[p[0] for p in px];ys=[p[1] for p in px];cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2;w,h=max(xs)-min(xs)+1,max(ys)-min(ys)+1
    return lambda x,y:(lambda v:c[0] if v<-.27 else c[1] if v<.33 else c[2])((x-cx)/w*.9+(y-cy)/h*1.15*k)
def base(a,c,p):
    px=poly(p);top=min(y for _,y in px);a.put(px,lambda x,y:c[0] if y<top+2 else c[1] if y<top+5 else c[2])
A={}
def tholin(n):   # round sticky drops of resin
    a=Art();c=['#ffe2a0','#ff8a4a','#b23a4a'];base(a,['#80485a','#5a3348','#43263c'],[(4,30),(9,28),(27,28),(33,30),(34,33),(30,35.5),(7,35.5),(3,33)])
    D=[(17.5,18,7.5,8.6),(8.5,25,5.4,6.4),(27.5,24,5.8,7.2),(20,30,4.4,3.7),(13,31.5,3,2.6)]
    for cx,cy,rx,ry in [D[i] for i in (0,2,1,3,4) if i<n]:
        px=ell(cx,cy,rx,ry)|(poly([(cx-rx*.5,cy-ry*.7),(cx-rx*.1,cy-ry-3.2),(cx+rx*.5,cy-ry*.7)]) if ry>5 else set())
        a.put(px,lambda x,y:c[2] if ((x+.5-cx+rx*.22)/rx)**2+((y+.5-cy+ry*.2)/ry)**2>.82 else c[1])
        for p in ell(cx-rx*.36,cy-ry*.34,rx*.3+.5,ry*.32+.5)&px:a.g[p]=c[0]
        if rx>5:
            for q in ((cx+rx*.38,cy+ry*.36),(cx+rx*.38-1,cy+ry*.36)):a.g[int(q[0]),int(q[1])]='#ffb066'
    return a.img()
def quartz(n):   # knife-sharp crystals fanning out from one root
    a=Art();c=['#ecd6ff','#a877ff','#5a34b8'];ox,oy=18,33
    S=[(-90,30,4.4),(-126,25,3.7),(-55,26,3.9),(-158,18,3.2),(-24,18,3.2)]
    for i in (3,4,1,2,0):
        if i>=n:continue
        d,L,w=S[i];r=math.radians(d);ux,uy=math.cos(r),math.sin(r);vx,vy=-uy,ux
        if vx>0:vx,vy=-vx,-vy     # v points to the lit side
        P=lambda t,s:(ox+ux*t+vx*s,oy+uy*t+vy*s);px=poly([P(1,w*.55),P(L*.66,w),P(L,0),P(L*.66,-w),P(1,-w*.55)])
        def f(x,y,ux=ux,uy=uy,vx=vx,vy=vy,w=w,L=L):
            s=(x+.5-ox)*vx+(y+.5-oy)*vy;t=(x+.5-ox)*ux+(y+.5-oy)*uy;return c[0] if s>w*.2 else c[1] if s>-w*.38 else c[2]
        a.put(px,f)
    base(a,['#5b4a94','#33285e','#261d4a'],[(8,31.5),(14,30),(22,30),(28,31.5),(29,34),(25,35.6),(11,35.6),(7,34)]);return a.img()
def star(n):     # a burst of six cut points, the biggest snowflake you ever saw
    a=Art();c=['#ffffff','#7df3e6','#2a8fa8'];cx,cy=18,18.5
    base(a,['#3f86a0','#23506a','#1a3a54'],[(8,32.4),(13,31),(24,31),(29,32.4),(29,34.4),(25,35.6),(11,35.6),(7,34.4)])
    S=[(-90,17.4),(-30,16),(-150,16),(30,15),(150,15)];keep=[S[i] for i in (0,1,2,3,4)[:n]]
    for k,(d,L) in enumerate([(d+30,8.4) for d in (-90,-30,-150,30,150)]+[(90,15)]+keep[::-1]):
        r=math.radians(d);ux,uy=math.cos(r),math.sin(r);w=3.5 if L>9 else 2.6;vx,vy=-uy,ux
        if vx*.6+vy>0:vx,vy=-vx,-vy
        P=lambda t,q:(cx+ux*t+vx*q,cy+uy*t+vy*q);px=poly([P(0,w*.7),P(4.6,w),P(L,0),P(4.6,-w),P(0,-w*.7)])
        a.put(px,(lambda x,y,vx=vx,vy=vy:c[0] if (x+.5-cx)*vx+(y+.5-cy)*vy>0 else c[1]) if L>9 else c[2])
    px=poly([(cx,cy-4.6),(cx+4.2,cy-2.2),(cx+4.2,cy+2.4),(cx,cy+4.8),(cx-4.2,cy+2.4),(cx-4.2,cy-2.2)]);a.put(px,lit(px,['#ffffff','#b9fbf3','#4fc4cf']),'#1d6f8c');return a.img()
CONES=((17,9,3.4,31.5,12.5),(27.6,20,2.5,33.4,7.4),(7.6,22,2.3,33.8,6.8),(21.6,27.4,1.7,35.2,5),(12.8,28.4,1.6,35.6,4.6))   # x, mouth, half width there, foot, half width there
def methane(n):  # small ice volcanoes; every ore taken blows the top off one, the smallest first
    a=Art();c=['#f0ffe0','#8ff0a0','#2f8f78'];base(a,['#3f9a80','#1f5a52','#173f40'],[(3,31),(9,29.6),(27,29.6),(33,31),(34.4,33.4),(29,36),(7,36),(1.6,33.4)])
    for k,(x,top,w,b,m) in enumerate(CONES):
        if k>=n:            # a broken stump, dark inside
            h=min(7,(b-top)*.42);t=b-h;W0=m*.8
            px=poly([(x-W0,t+1.6),(x-W0*.55,t-1),(x-W0*.2,t+1.4),(x+W0*.3,t-.4),(x+W0*.6,t+1.8),(x+W0,t+.4),(x+m,b),(x-m,b)])
            a.put(px,lambda X,Y,x=x,m=m:'#8fd8a8' if X+.5<x-m*.35 else '#4fae88' if X+.5<x+m*.3 else '#256f62')
            for p in ell(x,t+2,W0*.62,1.5 if m>5 else 1.1)&px:a.g[p]='#12343a'
            continue
        D=lambda q:w+(m-w)*q;H1=b-top
        px=poly([(x-w,top+.8),(x-w*.3,top-.6),(x+w*.35,top+.5),(x+w,top-.4),(x+D(.24),top+H1*.34),(x+D(.56),top+H1*.66),(x+m,b),(x-m,b),(x-D(.6),top+H1*.68),(x-D(.22),top+H1*.36)])
        def f(X,Y,x=x,top=top,b=b,w=w,m=m):
            t=(Y-top)/(b-top);u=(X+.5-x)/(w+(m-w)*t+.4);z=.16*((Y//3)%2);return c[0] if u<-.42+z else c[1] if u<.22+z else c[2]
        a.put(px,f);hole=ell(x,top+1.2,w-.7,1.5 if w>3 else 1)&px
        for p in hole:a.g[p]='#12343a'
        for X,Y in hole:
            if (X,Y+1) in px-hole:a.g[X,Y+1]=c[0] if X<x+1 else c[1]
        if w>2.4:
            for q,l in ((-.25,.5),(.3,.34)):
                for i in range(int((b-top)*l)):
                    p=(int(x+q*w+q*i*.55+(i//2%2)*.8),int(top+4+i))
                    if p in px:a.g[p]='#1f6a5c'
    return a.img()
def charon(n):   # one big cut gem hanging over broken stone
    a=Art();c=['#fff6cc','#ffd447','#d9742a'];base(a,['#6e5a48','#5a4632','#3c2e2a'],[(8,31.6),(12,30),(15,32),(21,32),(25,30),(29,31.6),(30,34.2),(25,35.6),(11,35.6),(7,34.2)])
    T,B,l,r,m=(18,1.6),(18,28),(7.6,11.5),(28.4,11.5),(15,13.2);m2=(22,13.2)
    whole=poly([T,(24,5),r,B,l,(12,5)]);a.put(whole,c[1])
    for P,k in(([T,(12,5),l,m],'#fff6cc'),([T,m,m2],'#ffeb9a'),([T,m2,r,(24,5)],'#ffd447'),([l,m,B],'#ffe27a'),([m,m2,B],'#ffc23c'),([m2,r,B],'#d9742a')):
        for p in poly(P)&whole:a.g[p]=k
    for p in((13,7),(12,8),(13,8),(12,9)):a.g[p]='#ffffff'
    for P in([(4,20),(6.4,17),(8.4,20.4),(6.2,25)],[(28.4,22.4),(30.4,19),(33,22),(30.6,27)]):px=poly(P);a.put(px,lit(px,c))
    return a.img()
def aurora(n,ph=0):  # ribbons of light, frozen while they waved
    a=Art();P=[['#d9ffee','#6df5c4','#2f9c86'],['#dcfbff','#62dcf0','#2f7fae'],['#efe2ff','#b07cf0','#6a42b8'],['#ffe3f6','#ff8ad8','#b0468f']]
    for (x0,y0,y1,w,am,s) in ((26.5,8,33,6,1.8,1.4),(9,11,33,6,1.8,3.2),(17.5,2,33,7,2.4,0))[0 if n>1 else 2:]:
        px={}
        for y in range(y0,y1):
            mx=x0+am*math.sin(y/4.1+s);ww=w*min(1,(y-y0+1.6)/6)
            for x in range(W):
                u=(x+.5-mx)/ww+.5
                if 0<=u<=1:px[x,y]=(u,math.cos(y/4.1+s))
        def f(x,y):
            u,k=px[x,y];b=P[(int((y+u*5)/7.5)+ph)%4];return b[0] if u<.3+k*.12 else b[1] if u<.72+k*.12 else b[2]
        a.put(set(px),f)
    base(a,['#ffffff','#dbe8ff','#a9bfe6'],[(4,32.4),(9,31),(14,32),(22,31),(28,32),(33,32.6),(33,34.6),(29,35.6),(7,35.6),(3,34.6)]);return a.img()
R=[('Tholin Amber',tholin),('Night Quartz',quartz),('Star Ice',star),('Methane Ice',methane),('Charon Crystal',charon),('Aurora Ice',aurora)]
# index.html keeps the pictures packed: per ore a palette, then for every stage runs of <length in base 36><letter>;
# '.' nothing, '!' ground shadow, '~' same as the full picture
A36='0123456789abcdefghijklmnopqrstuvwxyz'
def pack(imgs):
    full=imgs[0];pal=[];out=[]
    def ch(p):
        if p[3]==0:return '.'
        if p[3]<255:return '!'
        c='#%02x%02x%02x'%p[:3]
        if c not in pal:pal.append(c)
        return chr(65+pal.index(c))
    for n,i in enumerate(imgs):
        px=[('~' if n and i.getpixel((x,y))==full.getpixel((x,y)) else ch(i.getpixel((x,y)))) for y in range(H) for x in range(W)]
        s='';k=0
        while k<len(px):
            m=k
            while m<len(px) and px[m]==px[k] and m-k<35:m+=1
            s+=('' if m-k==1 else A36[m-k])+px[k];k=m
        out.append(s)
    assert len(pal)<26;return pal,out
def packed():
    import json;o=[]
    for k,f in ((1,tholin),(2,quartz),(3,star),(6,methane)):o.append([k,*pack([f(q) for q in (5,4,3,2,1)])])
    o.append([4,*pack([charon(5)])]);o.append([16,*pack([aurora(5)]+[aurora(1)]+[aurora(q,f) for f in (1,2,3) for q in (5,1)])])
    return json.dumps(o,separators=(',',':'))
if __name__=='__main__':
    for n,f in R:f(5).save('art/'+n.lower().replace(' ','-')+'.png')
    print(packed())
