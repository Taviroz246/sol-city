"""Draws Pluto's small things: O2 pole, chest, key, hatch, stairs, cave exit, flare, broken rover, antenna (Boss, 29 Dec 2026).
python3 tools/draw_props.py index.html  packs them into PROP in the game; without a file it only writes art/props.png."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from draw_ship import *
from draw_cave import RK,IC,rock,tooth
SH=(0,0,0,95)
def sh(a,cx,cy,rx,ry):a.p[a.ell(cx,cy,rx,ry)&(a.p[...,3]==0)]=SH
def pole(on):
    a=A(28,56);sh(a,14,51,12,3);G=['#eafcff','#93e2ff','#48b9ee','#2a78b4','#1b4a80'] if on else ['#c98a98','#8a4a60','#6a3450','#4c2742','#351c35']
    for s in(-1,1):l=a.poly([(14+s*2,41),(14+s*5,41),(14+s*11,51),(14+s*7,51)]);a.part(l,ST[1] if s<0 else ST[3],1)
    m=a.rect(12,8,4,42);a.part(m,a.cyl(m,WH),1)
    for y in(17,38):b=a.rr(9,y,10,4,1);a.part(b,a.cyl(b,OR),1)
    t=a.rr(8,21,12,17,3);a.part(t,a.cyl(t,G),1)
    if on:a.fill(a.rect(10,23,2,9),'#ffffff');[a.fill(a.rect(x,y,2,2),'#eafcff') for x,y in((15,33),(13,28),(16,25))]
    else:a.fill(a.rect(10,23,2,5),'#e0b0ba')
    k=a.ell(14,8,5,5);a.part(k,a.ball(14,8,5,['#ffffff','#c9f5ff','#6edcff','#3aa0d8'] if on else ['#ffd0d4','#ff7a84','#d84256','#8a2a44']),1)
    a.part(a.rect(12,13,4,2),ST[2],1);return a.img()
WD=['#e2a35c','#b5763f','#93592f','#6b3d28']
def box(op):
    a=A(32,28);sh(a,16,24.5,14,2.6)
    if op:
        l=a.poly([(5,3),(8,1),(24,1),(27,3),(27,11),(5,11)]);a.part(l,WD[3],1);a.fill(l&(a.y<3),WD[1]);a.fill(l&(a.y>=5),'#3a2030')
        for x in(8,22):a.fill(l&(a.x>=x)&(a.x<x+2),ST[2])
        i=a.rect(6,12,20,4);a.part(i,'#1d1430',1)
        b=a.rect(5,15,22,9)
    else:
        l=a.poly([(4,13),(5,8),(9,5),(23,5),(27,8),(28,13)]);a.part(l,a.vert(l,[WD[0],WD[1],WD[2]]),1);a.fill(l&(a.y<6),'#f6c98a');b=a.rect(5,14,22,10)
        for x in(8,22):a.fill(l&(a.x>=x)&(a.x<x+2),ST[0])
    a.part(b,WD[1],1);a.fill(b&(a.x<7),WD[0]);a.fill(b&(a.x>24),WD[2]);a.fill(b&(a.y>=22),WD[2]);a.dark(b&(a.y==18),1)
    for x in(8,22):a.fill(b&(a.x>=x)&(a.x<x+2),ST[1]);a.fill(b&(a.x==x)&(a.y%4==0),ST[0])
    if not op:k=a.rr(13,12,6,7,1);a.part(k,GO[1],1);a.fill(k&(a.y<14),GO[0]);a.fill(a.rect(15,15,2,3),OL)
    return a.img()
def key():
    a=A(20,20);r=a.ell(6.5,8.5,5.5,5.5);s=a.rect(11,7,8,3)|a.rect(14,10,2,3)|a.rect(17,10,2,4);m=r|s;a.part(m,GO[1],1);a.fill(r&(a.x+a.y<13),GO[0]);a.fill(m&(a.y==7)&(a.x>11),GO[0]);a.fill(m&(a.y>=12),GO[2]);a.fill(s&(a.y==9),GO[2])
    a.fill(a.ell(6.5,8.5,2.5,2.5),OL);return a.img()
def slab(a,m,seed):
    r=np.random.RandomState(seed);ys,xs=np.nonzero(m);a.part(m,(np.floor(((a.x-xs.min())/(xs.max()-xs.min())*.5+(a.y-ys.min())/(ys.max()-ys.min())*.8)*3.4).astype(int),RK))
    for i in range(10):x,y=r.randint(xs.min(),xs.max()),r.randint(ys.min(),ys.max());q=m&a.poly([(x,y),(x+6,y-3),(x+9,y+3),(x+3,y+6)]);(a.light(q,.12) if i%2 else a.dark(q,1))
    t=m.copy();t[2:]&=~m[:-2];a.fill(t,IC[1])
def hole():
    a=A(64,48);m=a.poly([(4,16),(11,6),(24,3),(42,3),(54,7),(60,17),(60,38),(54,45),(10,45),(4,38)]);slab(a,m,4)
    h=a.poly([(12,17),(18,11),(46,11),(52,17),(52,38),(47,42),(17,42),(12,38)]);a.part(h,'#04030c',2)
    for i in range(5):s=a.rect(16+i*3,14+i*5,32-i*6,4);a.fill(s,['#a9b1dc','#7a82b8','#50568c','#2f3364','#191b3c'][i]);a.fill(s&(a.y==14+i*5),['#e4e9ff','#a9b1dc','#6a70a6','#3f4478','#23264e'][i])
    for x,y in((20,39),(43,37)):a.fill(a.rect(x,y,2,2),'#7df3e6');a.fill(a.rect(x,y,1,1),'#eafffb')
    for x,h_ in((16,5),(47,6)):tooth(a,x,14,2.4,h_)
    return a.img()
def hatch():
    a=A(64,48);f=a.rr(8,7,48,38,4);a.part(f,ST[2]);a.fill(f&(a.y<9),ST[0]);a.fill(f&(a.y>42),ST[3])
    for s in(0,1):
        d=a.rr(12+s*20,11,19,30,1) if s else a.rr(13,11,18,30,1);a.part(d,a.cyl(d,WH[1:]),1);a.fill(d&(a.y<13),WH[0]);a.dark(d&(a.y==36),2)
    z=a.rect(12,14,40,4);a.fill(z,OL);a.fill(z&((a.x+a.y)%8<4),GO[1])
    for x in(15,27,35,48):a.dark(a.rect(x,38,2,2),2);a.light(a.rect(x,38,1,1),.8)
    for x in(10,53):
        for y in(12,25,38):a.fill(a.rect(x,y,2,2),ST[0])
    a.fill(a.rect(31,11,2,30),OL);return a.img()
def exit_():
    a=A(64,56);m=a.poly([(4,54),(5,26),(13,11),(27,3),(41,4),(53,13),(60,28),(60,54)]);slab(a,m,9)
    h=a.poly([(14,54),(14,30),(20,19),(30,14),(40,16),(48,25),(50,38),(50,54)]);a.part(h,'#2f5fa8',2)
    d=np.hypot((a.x-32)/17,(a.y-46)/30)
    for k,c in((.95,'#4c86d0'),(.75,'#7fb4ee'),(.54,'#b4dcfb'),(.34,'#e9f8ff')):a.fill(h&(d<k),c)
    a.fill(h&(a.y>=52),'#cfeaff')
    for x,h_ in((22,7),(29,4),(43,8)):tooth(a,x,19 if x>25 else 21,2.6,h_)
    for x in(31,35):a.fill(h&(a.x==x)&(a.y>22)&(a.y<40),'#dff3ff')
    return a.img()
def flare():
    a=A(20,24);sh(a,10,21,8,2);b=a.rr(4,18,12,3,1);a.part(b,a.cyl(b,ST),1);m=a.rr(7,8,6,11,1);R=['#ffc2c6','#ff7384','#e23f58','#a02a48'];a.part(m,a.cyl(m,R),1);a.fill(m&(a.y>=14)&(a.y<16),'#fff3d8');a.part(a.rect(8,5,4,2),ST[1],1);a.fill(a.rect(8,4,4,2),'#fff3c4');return a.img()
def wreck():   # the same rover, long dead: cracked glass, a lost wheel, snow
    a=A(84,60);sh(a,42,53,40,4.5)
    W2=['#c3c6da','#9ea3c0','#7d82a6','#5c6188','#444869']
    b=a.poly([(6,24),(44,21),(46,42),(8,45)]);a.part(b,a.vert(b,W2[1:4]))
    for x in range(12,44,7):a.dark(b&(a.x>=x)&(a.x<x+2),1)
    a.fill(b&a.poly([(6,35),(46,32),(46,36),(6,39)]),OR[3]);a.fill(b&a.poly([(20,34),(30,33),(30,37),(20,38)]),'#6b4a4a')
    c=a.poly([(44,12),(65,14),(69,30),(69,43),(45,42)]);a.part(c,a.cyl(c,W2));g=a.poly([(48,16),(62,17),(65,29),(48,28)]);a.part(g,'#1e2f52',1);a.fill(g&(a.x+a.y<68),'#35548a')
    for x,y in((55,18),(56,19),(56,20),(57,21),(58,22),(59,21),(60,20),(57,22),(56,23),(55,24),(58,23),(59,24),(60,25),(61,26)):a.fill(a.rect(x,y,1,1),'#e4efff')
    a.fill(c&a.poly([(44,35),(69,36),(69,39),(44,38)]),OR[3]);l=a.rr(68,33,5,7,1);a.part(l,'#4a4d6a',1)
    a.part(a.poly([(22,22),(24,22),(17,8),(15,9)]),W2[2],1);a.part(a.rect(13,6,4,4),'#7a5a40',1)
    for x,y in((15,44),(37,43)):
        w=a.ell(x,y,8.5,8.5);a.part(w,'#34375c');a.fill(a.ell(x-1,y-1,6.4,6.4),'#454a74');h=a.ell(x,y,3.6,3.6);a.part(h,W2[1],1);a.dark(h&(a.x>x),1)
    x=a.rect(54,43,8,3);a.part(x,ST[3],1)      # the empty axle
    w=a.ell(74,49,9,4.6);a.part(w,'#34375c');a.fill(a.ell(74,48,6.5,2.9),'#454a74');a.part(a.ell(74,48,2.8,1.4),W2[1],1)
    for q in([(6,24),(44,21),(44,23),(36,25),(28,24),(18,27),(6,27)],[(44,12),(65,14),(65,16),(56,17),(44,15)],[(26,53),(36,48),(48,48),(58,53)]):s=a.poly(q);a.fill(s,IC[1]);a.fill(s&~np.roll(s,1,0),IC[0])
    a.part(a.rect(49,30,1,1),OL,0);return a.img()
def ant(on):
    a=A(52,104);sh(a,26,97,22,4);b=a.poly([(9,97),(13,87),(39,87),(43,97)]);slab(a,b,5)
    for y in range(24,88):
        q=(y-24)*.15
        for x,c in((24-q,ST[0]),(27+q,ST[2])):a.fill(a.rect(int(x)-1,y,4,1),OL)
    for y in range(24,88):
        q=(y-24)*.15;a.fill(a.rect(int(24-q),y,2,1),ST[0]);a.fill(a.rect(int(27+q),y,2,1),ST[2])
    for y in range(30,86,14):
        q=(y-24)*.15;q2=(y-10)*.15
        a.part(a.rect(int(24-q),y,int(5+q*2),2),ST[1],1)
        for i in range(13):f=i/13;a.fill(a.rect(int(25-q+(2+q+q2)*f),y+2+i,1,1),ST[3])
    n=a.rect(24,20,5,8);a.part(n,ST[2],1);a.fill(n&(a.x<26),ST[0])
    d=a.ell(24,15,19,11)&(a.y<21);a.part(d,a.ball(24,14,19,WH,11));a.fill(a.ell(24,17,14,5.5)&d,'#6f78a4');a.fill(a.ell(24,18,10,3.4)&d,'#4f5785')
    a.part(a.poly([(24,17),(26,17),(38,7),(37,5)]),ST[1],1);e=a.rr(36,2,6,6,2);a.part(e,'#ffd447' if on else '#5a3040',1)
    if on:a.fill(a.rect(37,3,2,2),'#fff8d8')
    a.part(a.rect(24,0,2,4),ST[0],1);a.fill(a.rect(23,0,4,2),'#5dffa8' if on else '#7a2f3a')
    if not on:s=a.poly([(8,9),(18,5),(28,4),(26,7),(14,10)]);a.fill(s&d,IC[0])
    return a.img()
S=dict(pole0=pole(0),pole1=pole(1),box0=box(0),box1=box(1),key=key(),hatch=hatch(),hole=hole(),exit=exit_(),flare=flare(),wreck=wreck(),ant0=ant(0),ant1=ant(1))
if __name__=='__main__':
    o=Image.new('RGBA',(1500,900),'#4a4f7c');x=y=12;h=0
    for k,v in S.items():
        m=v.resize((v.width*4,v.height*4),0)
        if x+m.width>1490:x=12;y+=h+12;h=0
        o.alpha_composite(m,(x,y));x+=m.width+14;h=max(h,m.height)
    o.save('art/props.png')
    if len(sys.argv)>1:
        t='const PROP={'+',\n'.join(f"{k}:'{pack(few(v,50))}'" for k,v in S.items())+'};';f=sys.argv[1];s=open(f).read();s,n=re.subn(r"const PROP=\{.*?'\};",lambda _:t,s,flags=re.S);assert n==1;open(f,'w').write(s);print(len(t),'chars')
