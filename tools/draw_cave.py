"""Draws the cave mouth on Pluto, its ice, the expedition's lamp and the crew photo (Boss, 29 Dec 2026: scary).
python3 tools/draw_cave.py index.html  packs them into GAPE in the game; without a file it only writes art/cave.png."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from draw_ship import *
W,H,B=152,128,120      # B = the ground line
RK=['#8b93c9','#6a70a6','#4e5386','#383b67','#272a4e'];BK='#05040e'
IC=['#f4fbff','#c4e4fb','#8fbfe8','#5b8cc6','#365c96','#223a6b']
def rock(a,pts,seed):   # a boulder: lit top left, a few flat facets, snow on top
    m=a.poly(pts);ys,xs=np.nonzero(m);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    u=(a.x-x0)/max(1,x1-x0)*.55+(a.y-y0)/max(1,y1-y0)*.75;r=np.random.RandomState(seed)
    j=np.zeros((a.h,a.w))
    for i in range(9):cx,cy,w,h=r.randint(x0,x1+1),r.randint(y0,y1+1),r.randint(6,16),r.randint(5,12);j[a.poly([(cx-w,cy),(cx,cy-h),(cx+w,cy+2),(cx+2,cy+h)])]=r.choice([-.16,.16])
    a.part(m,(np.floor((u+j)*4.2).astype(int),RK))
    top=m.copy();top[3:]&=~m[:-3];top&=(a.y<y0+(y1-y0)*.55);a.fill(top,IC[1]);t1=m.copy();t1[1:]&=~m[:-1];a.fill(t1&top,IC[0])
    return m
MOUTH=[(33,B),(30,98),(35,82),(33,68),(43,54),(52,49),(60,43),(74,45),(84,41),(96,48),(108,53),(116,66),(114,80),(121,96),(118,B)]
TEETH=[(40,56,5,20),(48,50,4,12),(56,46,6,33),(66,44,4,15),(75,45,6,26),(85,42,4,17),(93,46,6,37),(102,50,4,14),(110,55,5,24)]
def tooth(a,x,y,w,h,up=0,dim=0):
    s=-1 if up else 1;m=a.poly([(x-w,y-3*s),(x+w,y-3*s),(x+w*.45,y+h*.5*s),(x+.6,y+h*s),(x-.6,y+h*s),(x-w*.55,y+h*.5*s)]);a.fill(a.out(m,1),OL)
    a.fill(m,IC[2+dim]);a.fill(m&(a.x<x-w*.25),IC[0+dim]);a.fill(m&(a.x>=x-w*.25)&(a.x<x),IC[1+dim]);a.fill(m&(a.x>x+w*.4),IC[min(5,3+dim)])
def cave():
    a=A(W,H);a.p[a.ell(76,B,72,7)]=(0,0,0,95)
    for i,q in enumerate([[(40,56),(48,24),(66,8),(92,6),(110,20),(118,52),(80,70)],[(6,B),(2,92),(12,66),(26,46),(46,38),(58,52),(44,80),(44,B)],[(108,B),(108,80),(98,52),(108,36),(128,44),(142,66),(150,94),(146,B)],[(30,62),(38,36),(60,26),(88,24),(112,34),(122,62),(76,56)]]):rock(a,q,3+i)
    rock(a,[(0,B+1),(4,100),(18,94),(30,104),(34,B+1)],11);rock(a,[(118,B+1),(122,102),(134,96),(148,104),(151,B+1)],12)
    m=a.poly(MOUTH);a.fill(a.out(m,3),'#1d1f40');a.fill(a.out(m,2),OL);a.fill(m,BK)
    # only the first step inside can be seen, then nothing
    a.fill(m&(a.y>B-5),'#1a1a38');a.fill(m&(a.y>B-9)&(a.y<=B-5)&((a.x+a.y)%2==0),'#1a1a38');a.fill(m&(a.y>B-13)&(a.y<=B-9)&((a.x+2*a.y)%4==0),'#14142c')
    for x0,x1,s in((30,40,1),(110,121,-1)):e=m&(a.x>=x0)&(a.x<x1)&(a.y>62);a.fill(e&((a.x*3+a.y)%4<2)&((a.x-30<6) if s>0 else (a.x>113)),'#15152e')
    keep=a.p.copy();rim=a.out(m,1)
    for t in((61,49,3,12),(81,48,3,13),(98,54,3,13)):tooth(a,*t,dim=3)
    for t in TEETH:tooth(a,*t)
    back=~rim&(a.y<72);a.p[back]=keep[back]
    for x,w,h in((37,4,13),(46,3,7),(107,3,8),(115,4,15)):tooth(a,x,B-3,w,h,up=1,dim=1)
    for x,y in((58,83),(76,73),(94,85)):a.fill(a.rect(x-1,y,1,1),'#ffffff')
    c=[(22,70),(25,78),(22,86),(27,94)]
    for (x,y),(X,Y) in zip(c,c[1:]):
        for i in range(9):f=i/8;a.fill(a.rect(int(x+(X-x)*f),int(y+(Y-y)*f),1,1),OL)
    return a.img()
def ice():   # the wall that fills the mouth, with something purple far behind it
    a=A(W,H);m=a.poly(MOUTH);a.fill(m,IC[3]);d=np.hypot((a.x-76)/44,(a.y-88)/40)
    a.fill(m&(d<.95),'#5f78c4');a.fill(m&(d<.68),'#6a62bd');a.fill(m&(d<.42),'#7a55c4');a.fill(m&(d<.2),'#9a74e0')
    r=np.random.RandomState(7)
    for i in range(30):x,y,w,h=r.randint(30,120),r.randint(42,B),r.randint(3,9),r.randint(12,34);q=m&a.poly([(x,y),(x+w,y+3),(x+w-2,y+h),(x-2,y+h-5)]);(a.light(q,.28) if i%3 else a.dark(q,1))
    e=m&~np.roll(m,-3,1);a.fill(m&~np.roll(m,3,1),IC[1]);a.fill(e,IC[4])
    t=m.copy();t[4:]&=~m[:-4];a.fill(t,IC[0])
    for pts in([(52,60),(60,74),(56,88),(66,104)],[(60,74),(74,80),(82,96)],[(100,62),(92,78),(98,92)],[(84,54),(80,66)]):
        for (x,y),(X,Y) in zip(pts,pts[1:]):
            n=int(max(abs(X-x),abs(Y-y)))
            for i in range(n+1):f=i/n;a.fill(m&a.rect(int(x+(X-x)*f),int(y+(Y-y)*f),1,2),'#ffffff')
    for x,h in((40,10),(54,6),(72,9),(90,6),(106,11)):a.fill(m&a.poly([(x-5,B),(x+5,B),(x,B-h)]),IC[1])
    a.fill(m&(a.y>=B-2),IC[0]);return a.img()
def lamp(on):   # an expedition lamp on a bent pole
    a=A(26,56);a.p[a.ell(12,53,9,2.6)]=(0,0,0,100)
    p=a.poly([(9,52),(12,52),(13,22),(11,10),(9,10),(10,24)]);a.part(p,['#6b4a35','#a87a50'][0],1);a.fill(p&(a.x<11),'#a87a50');a.part(a.rect(9,9,10,2),'#8c93b4',1)
    s=a.poly([(4,53),(17,53),(14,47),(8,46)]);a.part(s,RK[2],1);a.fill(s&(a.y<49),IC[1])
    a.part(a.rect(17,11,2,3),ST[1],1);t=a.rect(14,14,8,3);a.part(t,'#7d4a2d',1);g=a.rr(14,17,8,10,1);a.part(g,'#ffd98a' if on else '#23224a',1)
    if on:a.fill(a.rect(16,19,4,6),'#fff7d8')
    else:a.fill(a.rect(15,18,2,4),'#3d3d6e')
    a.fill(a.rect(17,17,1,10),'#7d4a2d');a.part(a.rect(14,27,8,2),'#7d4a2d',1);return a.img()
def photo():   # five people in front of the same cave. Only the driller's visor is clear
    a=A(168,112);a.fill(a.rect(0,0,168,112),'#f0e6c8');a.fill(a.rect(6,6,156,88),'#2b2550')
    sky=a.rect(6,6,156,88)
    for y,c in((20,'#342b5c'),(34,'#43345f'),(48,'#573e60')):a.fill(sky&(a.y>=y),c)
    r=np.random.RandomState(2)
    for i in range(26):a.fill(a.rect(r.randint(8,158),r.randint(8,40),1,1),'#d8cfee')
    im=Image.fromarray(a.p,'RGBA');c=cave().resize((114,96),0);im.alpha_composite(c.crop((0,0,114,82)),(27,12));a.p=np.array(im)
    a.fill(sky&(a.y>=78),'#6e5a72');a.fill(sky&(a.y>=78)&(a.y<80),'#a08aa0')
    def crew(x,y,h,suit,who):
        s=lambda v:v
        a.part(a.rr(x-8,y-17,16,16,3),suit[1]);a.fill(a.rect(x-8+1,y-16,3,14),suit[0]);a.fill(a.rect(x+5,y-16,2,14),suit[2])
        for d in(-6,1):a.part(a.rect(x+d,y-2,5,6+h),suit[1]);a.part(a.rect(x+d-1,y+3+h,7,3),'#4a3148',1)
        for d in(-11,8):a.part(a.rr(x+d,y-15,4,11,1),suit[1])
        a.part(a.rr(x-9,y-34,18,17,5),suit[0]);a.fill(a.rect(x+6,y-30,2,10),suit[2]);v=a.rr(x-6,y-30,12,9,3);a.fill(a.out(v,1),OL)
        if who:
            a.fill(v,'#e9b48a');a.fill(v&(a.y<y-27),'#5a3226');a.fill(v&(a.x<x-4)&(a.y<y-24),'#5a3226')
            for d in(-3,2):a.fill(a.rect(x+d,y-26,2,2),'#23182c')
            a.fill(a.rect(x-1,y-23,3,1),'#a8463f');a.fill(a.rect(x+3,y-24,2,1),'#d98d6a')
        else:a.fill(v,'#17183a');a.fill(v&((a.x-a.y)%12<2)&(a.y<y-24),'#2c2f5e')
        a.fill(a.rect(x-3,y-12,5,4),'#ffb347');a.fill(a.rect(x-2,y-11,2,2),'#fff0b0')
    old=['#e6dcc2','#c9b48e','#9a8466'];ora=['#ffce94','#e0934a','#a65f33'];blu=['#c7d6ee','#8ea6cf','#5f77a6']
    crew(36,80,3,old,0);crew(60,78,2,blu,0);crew(112,78,2,old,0);crew(136,80,3,blu,0)
    d=a.poly([(99,66),(103,66),(106,84),(101,95),(96,84)]);
    crew(85,80,4,ora,1)
    a.part(d,a.cyl(d,['#dfe6f8','#97a0c2','#6f78a4','#4f5785','#383f69']),1);a.dark(d&((a.y+a.x)%5<1),2);a.part(a.rect(98,62,6,5),RED_,1)
    a.fill(a.out(a.rr(80,42,8,5,1),1),OL);a.fill(a.rr(80,42,8,5,1),'#ffd98a');a.fill(a.rect(82,43,3,3),'#ffffff')    # the lamp on the helmet
    # a worn print: creases and a torn corner
    for i in range(112):a.light(a.rect(118+(i//30),i,1,1)&sky,.25)
    a.fill(sky&(a.x<8),'#241f42');a.p[a.poly([(150,112),(168,112),(168,98)])]=0
    for i in range(18):a.fill(a.rect(150+i,111-int(i*.78),1,1),'#c9bb92')
    return a.img()
RED_='#e0714f'
S=dict(cave=cave(),ice=ice(),lamp0=lamp(0),lamp1=lamp(1),photo=photo())
if __name__=='__main__':
    o=Image.new('RGBA',(1400,960),'#5a4460');z=4
    both=S['cave'].copy();both.alpha_composite(S['ice'])
    for i in both,:o.alpha_composite(i.resize((W*z,H*z),0),(10,10))
    o.alpha_composite(S['cave'].resize((W*z,H*z),0),(640,10));o.alpha_composite(S['lamp0'].resize((104,224),0),(1270,40));o.alpha_composite(S['lamp1'].resize((104,224),0),(1270,280));o.alpha_composite(S['photo'].resize((168*3,112*3),0),(60,560))
    o.save('art/cave.png')
    if len(sys.argv)>1:
        t='const GAPE={'+',\n'.join(f"{k}:'{pack(few(v,50))}'" for k,v in S.items())+'};';f=sys.argv[1];s=open(f).read();s,n=re.subn(r"const GAPE=\{.*?'\};",lambda _:t,s,flags=re.S);assert n==1;open(f,'w').write(s);print(len(t),'chars')
