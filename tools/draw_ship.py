"""Draws the ship and the drone (Boss picked "Capsule" and "Little Robot", 28 Dec 2026).
python3 tools/draw_ship.py index.html  packs them into ART in the game; also saves art/*.png."""
import re,sys
from PIL import Image,ImageDraw
import numpy as np,math
OL='#121833'
WH=['#ffffff','#eef1fb','#d5dcef','#b3bddb','#8a95bd','#666f9e'];OR=['#ffd691','#ffb04c','#f78f2e','#cb641f','#934124']
ST=['#c3cbe4','#97a0c2','#6f78a4','#4f5785','#383f69'];GO=['#fff0b4','#f8cd58','#d99a33','#a3672a','#6d4026'];GL=['#eafcff','#93e2ff','#44a5e0','#275f9f','#183a6b']
FR=['#ffffff','#d9f1ff','#a9d8f8'];CU=['#ffc79a','#d98a5c','#a65a45','#6f3a3c']
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
class A:
    def __init__(s,w,h):s.w,s.h=w,h;s.p=np.zeros((h,w,4),np.uint8);s.y,s.x=np.mgrid[:h,:w]
    def poly(s,pts,k=8):
        i=Image.new('L',(s.w*k,s.h*k));ImageDraw.Draw(i).polygon([(x*k,y*k) for x,y in pts],fill=255);a=np.array(i)[k//2::k,k//2::k]>0;return a
    def ell(s,cx,cy,a,b):return((s.x+.5-cx)/a)**2+((s.y+.5-cy)/b)**2<=1
    def rect(s,x,y,w,h):return(s.x>=x)&(s.x<x+w)&(s.y>=y)&(s.y<y+h)
    def rr(s,x,y,w,h,c=2):
        m=s.rect(x,y,w,h)
        for ax,ay in((x,y),(x+w-1,y),(x,y+h-1),(x+w-1,y+h-1)):m&=~((abs(s.x-ax)+abs(s.y-ay))<c)
        return m
    def prof(s,cx,pts):   # silhouette from (y, half width) points
        L=[(cx-w,y) for y,w in pts];return s.poly(L+[(2*cx-x,y) for x,y in reversed(L)])
    def fill(s,m,c):
        if isinstance(c,str):s.p[m]=(*hx(c),255)
        else:
            idx,ramp=c;pal=np.array([hx(q)+(255,) for q in ramp],np.uint8);s.p[m]=pal[np.clip(idx,0,len(ramp)-1)[m]]
    def out(s,m,n=2):
        g=m.copy()
        for i in range(n):
            q=g.copy();q[1:]|=g[:-1];q[:-1]|=g[1:];q[:,1:]|=g[:,:-1];q[:,:-1]|=g[:,1:];g=q
        return g
    def part(s,m,c,n=2,line=OL):
        if n:s.fill(s.out(m,n),line)
        s.fill(m,c)
    def cyl(s,m,ramp,lit=(.1,.3,.52,.72,.88)):   # light from the left, row by row
        idx=np.zeros((s.h,s.w),int)
        for y in range(s.h):
            xs=np.nonzero(m[y])[0]
            if len(xs):
                u=(s.x[y]-xs[0])/max(1,xs[-1]-xs[0]);v=np.where(u<.1,1.4,np.searchsorted(np.array(lit),u)*1.0)
                idx[y]=np.floor(v).astype(int)
        return idx,ramp
    def ball(s,cx,cy,r,ramp,ry=None):
        ry=ry or r;d=np.hypot((s.x+.5-cx+r*.35)/r,(s.y+.5-cy+ry*.4)/ry);return np.digitize(d,[.32,.72,1.02,1.25]),ramp
    def vert(s,m,ramp):
        ys=np.nonzero(m)[0];return((s.y-ys.min())*len(ramp)//max(1,ys.max()-ys.min()+1)),ramp
    def dark(s,m,k=1):   # one step darker on anything already painted
        q=s.p[m].astype(float);q[:,:3]*=(.86,.86,.93) if k==1 else (.7,.72,.84);s.p[m]=q.astype(np.uint8)
    def light(s,m,k=.5):
        q=s.p[m].astype(float);q[:,:3]+=(255-q[:,:3])*k;s.p[m]=q.astype(np.uint8)
    def shadow(s,m):s.p[m&(s.p[...,3]==0)]=(0,0,0,90)
    def img(s):return Image.fromarray(s.p,'RGBA')
def door(a,cx,y,w,h,arch=True):
    m=a.rr(cx-w//2,y,w,h,5 if arch else 2);m|=a.rect(cx-w//2,y+h-6,w,6);a.fill(a.out(m,3),'#4f5785');a.part(m,'#ffdf8a',2);a.fill(m&(a.y<y+8),'#fff3c4')
    a.fill(m&a.rect(cx-w//2+3,y+h-17,w-6,17),'#f0b15a');a.fill(m&a.rect(cx-w//2+3,y+h-17,w-6,2),'#ffcf7c');a.fill(m&(a.x<cx-w//2+2),'#fff8dc')
def glass(a,m):
    a.fill(a.out(m,3),ST[2]);a.part(m,a.vert(m,GL[1:]),2);xs=np.nonzero(m)[1];ys=np.nonzero(m)[0];x0,y0=xs.min(),ys.min()
    d=(a.x-x0)+(a.y-y0);a.fill(m&(d>5)&(d<11),GL[0]);a.fill(m&(d>13)&(d<16),GL[1])
def leg(a,cx,side,top,foot,spread):
    x=lambda v:cx+side*v
    s=a.poly([(x(top[0]),top[1]),(x(top[0]+7),top[1]),(x(spread+3),foot-3),(x(spread-3),foot-3)]);a.part(s,ST[1] if side<0 else ST[3]);
    p=a.poly([(x(top[0]-12),top[1]+12),(x(top[0]-10),top[1]+9),(x(spread),foot-9),(x(spread-1),foot-6)]);a.part(p,ST[2],1)
    k=a.poly([(x(top[0]+1),top[1]+5),(x(top[0]+7),top[1]+5),(x(spread+1),foot-13),(x(spread-4),foot-13)]);a.fill(k&s,OR[1] if side<0 else OR[3])
    f=a.rr(x(spread)-10,foot-4,20,5,2);a.part(f,a.vert(f,[ST[0],ST[1],ST[3]]))
def frost(a,m,seed,n=6):
    r=np.random.RandomState(seed);ys,xs=np.nonzero(m)
    for i in range(n):
        x=r.randint(xs.min(),xs.max());c=np.nonzero(m[:,x])[0]
        if len(c):a.fill(m&a.rect(x,c[0],r.randint(3,8),r.randint(1,4)),FR[0]);a.fill(m&a.rect(x+1,c[0]+2,2,r.randint(1,4)),FR[2])
def panels(a,m,ys,xs):
    for y in ys:a.dark(m&(a.y==y),2);a.light(m&(a.y==y+1),.55)
    for x,y0,y1 in xs:a.dark(m&(a.x==x)&(a.y>=y0)&(a.y<=y1),2)
def rivets(a,pts):
    for x,y in pts:a.dark(a.rect(x,y,2,2),2);a.light(a.rect(x,y,1,1),.9)
def ship(op):   # the capsule; op = door open and ramp down (on the ground)
    a=A(112,124);c=56
    nz=a.poly([(44,100),(68,100),(73,109),(39,109)]);a.part(nz,a.cyl(nz,ST))
    for s in(-1,1):leg(a,c,s,(27,82),114,42)
    for s in(-1,1):   # side tanks
        t=a.rr(c+s*37-7,56,14,34,5);a.part(t,a.cyl(t,CU+['#4f2b35']));a.fill(t&((a.y==64)|(a.y==65)|(a.y==81)|(a.y==82)),ST[1])
    b=a.prof(c,[(34,22),(40,28),(48,32),(60,34),(80,34),(92,31),(99,25)]);a.part(b,a.cyl(b,WH))
    a.dark(b&(a.y>91));panels(a,b,[50,91],[(36,51,58),(77,51,58),(33,66,90),(79,66,90)])
    st=b&(a.y>=59)&(a.y<66);a.fill(st,a.cyl(st,OR));a.dark(b&(a.y==66),2)
    rivets(a,[(28,53),(42,53),(69,53),(82,53),(28,86),(82,86)])
    col=a.rr(c-25,31,50,6,2);a.part(col,a.cyl(col,ST))
    h=a.prof(c,[(7,9),(9,15),(13,20),(20,23),(31,23)]);a.part(h,a.cyl(h,WH))
    glass(a,a.rr(c-15,15,29,12,4))
    frost(a,h&(a.y<14),3,3);frost(a,b&(a.y<46)&((a.x<34)|(a.x>78)),5,4)
    if op:
        door(a,c,74,18,29);r=a.poly([(47,103),(65,103),(70,114),(42,114)]);a.part(r,a.vert(r,[ST[1],ST[2],ST[3]]),1);a.fill(r&((a.y==106)|(a.y==110)),ST[4])
    else:
        m=(a.rr(47,71,18,29,5)|a.rect(47,90,18,10))&b;a.fill(a.out(m,3)&b,'#4f5785');a.part(m,a.cyl(m,ST),2);a.fill(a.out(m,2)&~b&(a.y>99),OL);w=a.rr(52,77,8,7,2);a.part(w,'#ffdf8a',1);a.dark(m&(a.y==91),2)
    for x,i in((17,0),(89,1)):   # the tank windows: engine left, fuel right
        a.part(a.rect(x,68,6,12),'#23224a',1)
    p=a.ell(36.5,77,4.6,4.6);a.fill(a.out(p,2),ST[3]);a.part(p,GL[1],1);a.fill(p&(a.x+a.y<112),GL[0])
    a.part(a.rr(72,70,8,16,1),'#2c3352',1)
    for i,k in enumerate(['#5dff9e','#ffb347','#5dff9e']):a.fill(a.rect(74,72+i*4,4,2),k)
    a.part(a.rect(55,1,2,6),ST[0],1);l=a.rect(54,-1,4,4);a.part(a.rect(54,1,4,3),'#ff4d4d',1);a.fill(a.rect(54,1,2,1),'#ffb0b0')
    a.dark(a.rect(63,44,9,1),2);a.dark(a.rect(66,46,7,1),2);a.dark(a.rect(41,70,1,1))
    return a.img()
def drill(a,cx,y,d):
    n=[5,7,9,12][d];w=[2,3,4,5][d];col=[ST,['#fff0b4','#e0b04a','#a3672a','#6d4026','#4a2b20'],['#ffd8d0','#ff7a66','#c23a4a','#7a2440','#4a1a30'],['#eafcff','#7ff0ff','#38b4d8','#256a9c','#183a6b']][d]
    m=a.poly([(cx-w,y),(cx+w,y),(cx+.6,y+n),(cx-.6,y+n)]);a.part(m,a.cyl(m,col),1);a.dark(m&((a.x+2*a.y)%6<2),2)
    a.part(a.rect(cx-w-1,y-2,2*w+2,2),ST[1],1)
def crate(a,cx,y,m,s):
    w,h=[(5,5),(6,7),(8,9),(9,11)][m];x=cx if s>0 else cx-w;t=a.rr(x,y,w,h,1);a.part(t,a.cyl(t,CU+['#4f2b35']),1);a.fill(t&(a.y==y+h//2),GO[1])
    if m==3:a.fill(t&(a.y==y+2),GO[1])
def dome():
    a=A(52,50);c=26;b=a.ell(c,17,11,10.6);a.part(b,a.ball(c,17,11,WH),2);v=b&a.ell(c,15,8.5,4.4);a.fill(a.out(v,1)&b,OL);a.fill(v,'#14284f')
    a.part(a.rect(c-1,3,2,3),'#ff4d4d',1);return a.img()
def ring():
    a=A(52,50);c=26;r=a.ell(c,22,17,4)&~a.ell(c,21,13,2.6)&(a.y>=21);a.part(r,a.cyl(r,OR),1)
    for s in(-1,1):a.part(a.rect(c+s*17-2,18,4,5),ST[1],1)
    return a.img()
def crates(m):
    a=A(52,50)
    for s in(-1,1):crate(a,26+s*7,26,m,s)
    return a.img()
def bit(d):
    a=A(52,50);a.part(a.rect(23,26,6,3),ST[2],1);drill(a,26,30,d);return a.img()
def jets():   # the lost part: the thruster ring
    a=A(32,30);a.p[25:28,4:28]=(0,0,0,100);c=16;r=a.ell(c,15,13,8)&~a.ell(c,13,8.5,4);a.part(r,a.cyl(r,OR))
    for s in(-1,1):
        t=a.rr(c+s*12-3,8,6,11,2);a.part(t,a.cyl(t,ST));a.fill(a.rect(c+s*12-2,20,4,2),'#6ef6ff')
    return a.img()
CH='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
def pack(im):   # width, height, colours, then letters with a repeat count
    p=list(im.getdata());pal=sorted({q for q in p if q[3]});assert len(pal)<=len(CH),len(pal);k={q:CH[i] for i,q in enumerate(pal)};o='';i=0
    while i<len(p):
        j=i
        while j<len(p) and (p[j]==p[i] or not(p[j][3] or p[i][3])):j+=1
        o+=(k[p[i]] if p[i][3] else '.')+(str(j-i) if j-i>1 else '');i=j
    return f"{im.width} {im.height} {' '.join('%02x%02x%02x'%q[:3]+('' if q[3]==255 else '%02x'%q[3]) for q in pal)}|{o}"
def few(im,n):   # merge near-identical shades
    al=np.array(im)[...,3];q=im.convert('RGB').quantize(n,method=0,dither=0).convert('RGB');a=np.dstack([np.array(q),al]);a[al==0]=0;return Image.fromarray(a,'RGBA')
if __name__=='__main__':
    L=dict(ship=few(ship(1),48),fly=few(ship(0),48),dome=dome(),ring=ring(),jets=jets(),**{f'crate{m}':crates(m) for m in range(4)},**{f'bit{d}':bit(d) for d in range(4)})
    for k in('ship','fly','jets'):L[k].save(f'art/{k}.png')
    o=Image.new('RGBA',(52,50))
    for k in('crate1','bit1','dome','ring'):o.alpha_composite(L[k])
    o.save('art/drone.png')
    t='const ART={'+',\n'.join(f"{k}:'{pack(v)}'" for k,v in L.items())+'};';f=sys.argv[1];s=open(f).read();s,n=re.subn(r"const ART=\{.*?'\};",lambda _:t,s,flags=re.S);assert n==1;open(f,'w').write(s);print(len(t),'chars')
