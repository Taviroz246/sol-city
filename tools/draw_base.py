"""Draws the five base buildings in the ship's style (Boss asked 28 Dec 2026).
python3 tools/draw_base.py index.html  packs them into BASE in the game; python3 tools/draw_base.py  only writes art/base.png."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from draw_ship import *
W,H,B=76,80,74      # B = the ground line
RED=['#ffb59a','#e0714f','#a9443f','#6f2b38','#45203a']
def new():a=A(W,H);a.p[a.ell(38,B,36,4)]=(0,0,0,90);return a
def crateb(a,x,y,w,h,c):
    m=a.rr(x,y,w,h,1);a.part(m,c[1],1);a.fill(m&(a.y<y+2),c[0]);a.fill(m&(a.x>=x+w-2),c[2]);a.dark(m&(a.y==y+h//2),1)
ORES=[['#eafcff','#9fc4dc','#6d93b4'],['#ffe2a0','#ff8a4a','#c25a30'],['#f0ffe0','#8df0a0','#4fae74'],['#ffd9a8','#c96f4a','#8a4438'],['#ecd6ff','#a877ff','#6d46c4'],['#ffffff','#bfe6ff','#7fb0d8']]
def store(n):   # rounded warehouse; n = how full
    a=new();c=38
    arch=(a.ell(c,B-20,33,31)&(a.y<B-19))|a.rect(c-33,B-20,66,20)
    a.part(arch,WH[2]);d=np.hypot((a.x+.5-c)/33,(a.y+.5-(B-20))/31)
    rib=arch&((a.y>=B-20)&(abs(a.x+.5-c)>27)|(a.y<B-20)&(d>.8));ang=np.degrees(np.arctan2(-(a.y+.5-(B-20)),a.x+.5-c))
    idx=np.where(a.y>=B-20,np.where(a.x<c,0,4),np.clip((190-ang)//38,0,4)).astype(int);idx=np.where(a.y>=B-20,np.where(a.x<c,1,4),np.array([4,3,2,1,0,1])[np.clip(ang//32,0,5).astype(int)]);a.fill(rib,(idx,OR));a.fill(rib&(d>.93)&(a.y<B-20)&(ang>70)&(ang<150),OR[0])
    inn=arch&~rib;a.fill(a.out(inn,1)&rib,OL);a.fill(inn,a.cyl(inn,WH[1:5],(.12,.45,.8)))
    for x in(20,29,47,56):a.dark(inn&(a.x==x)&(a.y<B-30),1)
    o=a.rr(c-19,B-28,38,28,4)|a.rect(c-19,B-8,38,8);a.fill(a.out(o,3)&arch,ST[2]);a.part(o,'#1c1b3d',1);a.fill(o&(a.y>B-5),'#2c2a55');a.fill(o&(a.y<B-24),'#15142f')
    P=[(21,65,0),(31,65,3),(41,65,1),(25,56,4),(36,56,2),(46,56,5),(30,48,1),(41,48,0)]
    for x,y,k in P[:[0,3,5,8][n]]:crateb(a,x,y,9,8,ORES[k])
    if n==0:crateb(a,43,66,9,7,ST[:1]+ST[1:3])
    l=a.rr(c-6,B-41,12,7,1);a.part(l,'#2c3352',1);a.fill(a.rect(c-4,B-39,4,3),'#ffb347');a.fill(a.rect(c+1,B-39,3,3),'#6ef6ff')
    v=a.rr(c-6,B-56,12,5,1);a.part(v,a.vert(v,ST[:3]),1)
    for x,s in((5,0),(66,1)):t=a.rr(x-1,B-12,7,12,2);a.part(t,a.cyl(t,CU+['#4f2b35']),1);a.fill(t&(a.y==B-8),GO[1])
    return a.img()
def bench():
    a=new();c=36
    # crane: mast and arm; the hook is drawn by the game
    m=a.rect(56,8,5,30);a.part(m,OR[2]);a.fill(m&(a.x<58),OR[0]);[a.dark(m&(a.y==y),2) for y in range(12,38,5)]
    j=a.poly([(28,9),(72,6),(72,11),(28,12)]);a.part(j,OR[1]);a.fill(j&(a.y>9),OR[3]);[a.dark(j&(a.x==x),2) for x in range(32,72,6)]
    q=a.rr(66,10,8,8,1);a.part(q,a.cyl(q,ST),1)
    r=a.poly([(10,28),(62,28),(68,37),(4,37)]);a.part(r,a.vert(r,[ST[0],ST[1],ST[2]]));[a.dark(r&(a.x==x),1) for x in range(12,66,8)]
    b=a.rr(6,37,60,B-37,2)|a.rect(6,B-5,60,5);a.part(b,a.cyl(b,WH));s=b&(a.y>=40)&(a.y<45);a.fill(s,a.cyl(s,OR));a.dark(b&(a.y==45),2);a.dark(b&(a.y>=B-4),1)
    rivets(a,[(8,48),(62,48),(8,66),(62,66)])
    door(a,18,52,16,22);w=a.rr(33,50,28,13,2);a.fill(a.out(w,2),ST[2]);a.part(w,'#23224a',1)
    a.fill(a.rect(36,53,2,8),ST[0]);a.fill(a.rect(35,52,4,2),ST[0]);a.fill(a.rect(42,53,6,3),RED[1]);a.fill(a.rect(44,56,2,5),GO[2]);a.fill(a.rect(52,53,2,8),'#ffb347');a.fill(a.rect(51,58,4,3),ST[1]);a.light(w&((a.x+a.y)%31<2),.18)
    t=a.rr(32,65,31,3,1);a.part(t,a.vert(t,GO[1:4]),1);[a.part(a.rect(x,69,2,B-69),GO[3],1) for x in(35,58)]
    k=a.rr(41,68,11,6,1);a.part(k,RED[1],1);a.fill(k&(a.y==70),RED[3]);a.fill(a.rect(45,66,3,1),ST[0])
    return a.img()
def smelt(on):
    a=new()
    ch=a.poly([(12,4),(24,4),(26,44),(10,44)]);a.part(ch,a.cyl(ch,WH));[a.fill(ch&(a.y>=y)&(a.y<y+4),a.cyl(ch&(a.y>=y)&(a.y<y+4),OR)) for y in(9,)];tp=a.rr(10,2,16,4,1);a.part(tp,a.cyl(tp,ST),1);a.dark(ch&(a.y==24),2)
    h=a.poly([(50,20),(70,20),(64,34),(56,34)]);a.part(h,a.cyl(h,ST));a.fill(a.rect(52,21,16,2),'#23224a')
    b=a.prof(38,[(29,17),(34,26),(41,32),(52,34),(B,34)]);c=['#e39a76','#c0694f','#9a4b45','#743743','#4f2a3d'];a.part(b,a.cyl(b,c))
    for i,y in enumerate(range(36,B,6)):   # bricks, a few only
        for x in range(4+(i%2)*6,72,12):
            if (x*7+y*3)%5<3:q=b&a.rect(x,y,9,4);a.light(q&(a.y==y),.22);a.dark(q&(a.y==y+3),1)
    for y in(43,):z=b&(a.y>=y)&(a.y<y+4);a.fill(z,a.cyl(z,ST));a.dark(b&(a.y==y+4),2);rivets(a,[(x,y+1) for x in(9,22,52,64)])
    z=b&(a.y>=B-4);a.fill(z,a.cyl(z,ST))
    o=(a.ell(34,60,13,11)&(a.y<61))|a.rect(21,60,26,B-61);a.fill(a.out(o,4)&b,OL);a.fill(a.out(o,3)&b,ST[1]);a.part(o,'#ff7a2e' if on else '#2a1c30',1)
    if on:
        a.fill((a.ell(34,64,10,9)&(a.y<65)|a.rect(24,64,20,B-65)),'#ffb23c');a.fill((a.ell(34,68,6,6)&(a.y<69)|a.rect(28,68,12,B-69)),'#fff3c4')
    else:[a.fill(a.rect(x,y,3,2),k) for x,y,k in((25,70,'#8a3a35'),(31,71,'#c2503a'),(38,70,'#8a3a35'),(35,68,'#5a2a35'))]
    for x in(27,34,41):a.fill(o&(a.x==x)&(a.y<59),'#5a2430' if on else '#15142f')
    g=a.rr(56,52,10,15,2);a.fill(a.out(g,2),ST[2]);a.part(g,'#1f5a48',1);a.fill(g&(a.y>57),'#5dffa8' if on else '#2f8f5c');a.fill(g&(a.x<58)&(a.y>53),'#c9ffe2' if on else '#7fc4a4')
    return a.img()
def pad():
    a=new();a.p[...]=0;a.p[a.ell(38,61,36,14)]=(0,0,0,90)
    d=a.ell(38,57,34,15);lo=d.copy()
    for i in range(5):lo[1:]|=lo[:-1]
    a.part(lo,a.cyl(lo,ST[1:]));a.fill(a.out(d,1)&lo,OL);a.fill(d,a.cyl(d,WH[2:],(.2,.6,.85)))
    r=a.ell(38,57,27,11.4)&~a.ell(38,57,22.5,9);a.fill(r,a.cyl(r,OR));i=a.ell(38,57,22.5,9);a.fill(i,'#4f5785');a.fill(i&(a.y<53),'#5f689a')
    z=a.poly([(41,49),(32,58),(37,58),(34,65),(45,55),(39,55)]);a.fill(z&i,'#ffd447')     # a charging bolt
    p=a.rr(4,27,9,24,2);a.part(p,a.cyl(p,WH));s=p&(a.y>=31)&(a.y<34);a.fill(s,a.cyl(s,OR));a.part(a.rr(6,37,5,8,1),'#23224a',1);a.part(a.rect(7,23,2,3),ST[1],1)
    for x,y in((13,46),(15,48),(16,50),(18,52),(20,53)):a.fill(a.rect(x,y,3,2),OL)     # cable
    return a.img()
def garage(op):
    a=new()
    r=a.poly([(14,20),(62,20),(72,31),(4,31)]);a.part(r,a.vert(r,OR[:4]));[a.dark(r&(a.x==x),1) for x in range(12,70,9)]
    b=a.rr(4,31,68,B-31,2)|a.rect(4,B-5,68,5);a.part(b,a.cyl(b,WH));a.dark(b&(a.y>=B-3),1)
    o=a.rr(13,40,50,B-40,3)|a.rect(13,60,50,B-60);a.fill(a.out(o,3)&b,ST[2]);a.part(o,'#1c1b3d',1)
    if op:
        a.fill(o&(a.y>=B-6),'#34325f');a.fill(o&(a.y<44),ST[2]);a.fill(o&(a.y==43),ST[3])
        for x in(24,46):a.fill(a.rect(x,46,8,2),'#fff3c4')
        w=o&a.rect(18,52,40,16);a.fill(w&(a.y==56),'#4f5785')
        for x,k in((21,ST[0]),(26,OR[1]),(31,ST[0])):a.fill(a.rect(x,57,2,5),k)
        for y in(0,5):t=a.ell(51,B-4-y,5,3.4);a.part(t,'#383f69',1);a.fill(a.ell(51,B-5-y,2,1.2),ST[1])
        t=a.rr(18,B-10,12,8,1);a.part(t,RED[1],1);a.fill(t&(a.y==B-7),RED[3])
    else:
        for y in range(41,B,5):z=o&(a.y>=y)&(a.y<y+5);a.fill(z,ST[1]);a.fill(z&(a.y==y),ST[0]);a.fill(z&(a.y==y+4),ST[3])
        z=o&(a.y>=56)&(a.y<61);a.fill(z&((a.x+a.y)%10<5),GO[1]);a.fill(z&((a.x+a.y)%10>=5),OL);a.part(a.rect(34,66,8,2),ST[3],1)
    a.part(a.rr(33,33,10,4,1),'#23224a',1)
    n=a.rr(17,14,12,7,1);a.part(n,a.vert(n,ST[:3]),1);a.part(a.rect(54,12,2,8),ST[1],1);a.part(a.rect(53,10,4,3),'#ff4d4d',1)
    return a.img()
S=dict(store0=store(0),store1=store(1),store2=store(2),store3=store(3),bench=bench(),smelt0=smelt(0),smelt1=smelt(1),pad=pad(),garage0=garage(0),garage1=garage(1))
if __name__=='__main__':
    z=4;o=Image.new('RGBA',(W*z*5+60,H*z*2+20),'#4a3550')
    for i,k in enumerate(['store0','store3','bench','smelt0','smelt1','pad','garage0','garage1','store1','store2']):m=S[k].resize((W*z,H*z),0);o.alpha_composite(m,(i%5*(W*z+15),i//5*(H*z+20)))
    o.save('art/base.png')
    if len(sys.argv)>1:
        t='const BASE={'+',\n'.join(f"{k}:'{pack(few(v,50))}'" for k,v in S.items())+'};';f=sys.argv[1];s=open(f).read();s,n=re.subn(r"const BASE=\{.*?'\};",lambda _:t,s,flags=re.S);assert n==1;open(f,'w').write(s);print(len(t),'chars')
