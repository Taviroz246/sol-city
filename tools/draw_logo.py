"""Draws the Suryanaut logo (Boss picked "B", 28 Dec 2026).
python3 tools/draw_logo.py index.html  writes the letters into the title; also saves art/suryanaut-logo.png."""
import sys,io,re,base64
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math
# own letters: 30 high, 8 thick, cut corners
H=30;T=8
def P(w,add,cut=()):
    m=Image.new('1',(w,H));d=ImageDraw.Draw(m)
    for p in add:d.polygon(p,fill=1) if len(p)>2 else d.rectangle(p,fill=1)
    for p in cut:d.polygon(p,fill=0) if len(p)>2 else d.rectangle(p,fill=0)
    return np.array(m)
def corners(w,tl=1,tr=1,bl=1,br=1,c=4):
    o=[]
    if tl:o.append([(-1,-1),(c-1,-1),(-1,c-1)])
    if tr:o.append([(w,-1),(w-c,-1),(w,c-1)])
    if bl:o.append([(-1,H),(c-1,H),(-1,H-c)])
    if br:o.append([(w,H),(w-c,H),(w,H-c)])
    return o
def full(w):return [(0,0),(w-1,H-1)]
S=P(24,[full(24)],[[(8,7),(23,10)],[(0,19),(15,22)]]+corners(24)+[[(24,11),(20,11),(24,15)],[(-1,18),(3,18),(-1,14)]])
U=P(25,[full(25)],[[(8,0),(16,21)]]+corners(25,0,0))
R=P(25,[full(25)],[[(8,7),(16,11)],[(8,19),(16,29)],[(25,14),(21,17),(25,20)]]+corners(25,0,1,0,0))
Y=P(26,[[(0,0),(8,0),(13,9),(17,0),(25,0),(25,3),(16,19),(16,29),(9,29),(9,19),(0,3)]])
A=P(26,[full(26)],[[(8,9),(17,14)],[(8,22),(17,29)]]+corners(26,1,1,0,0,8))
A0=P(26,[full(26)],[[(8,10),(17,29)]]+corners(26,1,1,0,0,8))
N=P(26,[[(0,0),(7,0)],[(0,0),(7,29)],[(18,0),(25,29)],[(0,0),(8,0),(25,22),(25,29),(17,29),(0,8)]])
TT=P(24,[[(0,0),(23,7)],[(8,0),(15,29)]])
L=dict(S=S,U=U,R=R,Y=Y,A=A,a=A0,N=N,T=TT)
KERN={('R','Y'):-1,('Y','A'):-2,('Y','a'):-2,('U','T'):0}
def word(s,gap=3):
    x=0;pos=[]
    for i,c in enumerate(s):
        if i:x+=gap+KERN.get((s[i-1],c),0)
        pos.append(x);x+=L[c].shape[1]
    m=np.zeros((H,x),bool)
    for c,p in zip(s,pos):m[:,p:p+L[c].shape[1]]|=L[c]
    return m,pos
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
class C:
    def __init__(s,w,h):s.a=np.zeros((h,w,4),np.uint8);s.w=w;s.h=h
    def m(s,mask,x,y,col):
        ys,xs=np.nonzero(mask);ys=ys+y;xs=xs+x;k=(ys>=0)&(ys<s.h)&(xs>=0)&(xs<s.w);s.a[ys[k],xs[k]]=(*hx(col),255)
def sh(m,dx,dy):
    o=np.zeros_like(m);h,w=m.shape
    o[max(dy,0):h+min(dy,0),max(dx,0):w+min(dx,0)]=m[max(-dy,0):h-max(dy,0),max(-dx,0):w-max(dx,0)];return o
def grow(m,n=1):
    for _ in range(n):m=m|sh(m,1,0)|sh(m,-1,0)|sh(m,0,1)|sh(m,0,-1)
    return m
WARM=['#fffbe6','#fff0b8','#ffdc7c','#ffc04e','#ff9d3a','#f57a35']
ICE=['#ffffff','#eef4ff','#d3e2fb','#b0c8f0','#8fa9e0','#7489cf']
def letters(cv,m,x,y,pal,edge,side,dark='#150f33',ext=4):
    p=8;M=np.pad(m,p);x-=p;y-=p
    e=M.copy()
    for i in range(1,ext+1):e|=sh(M,0,i)
    cv.m(grow(e,2),x,y,dark)
    for i in range(ext,0,-1):cv.m(sh(M,0,i),x,y,side[1] if i>ext//2 else side[0])
    yy=np.arange(M.shape[0])[:,None]-p;xx=np.arange(M.shape[1])[None,:]
    t=np.clip(yy/(H-1),0,1)*(len(pal)-1)
    f=t-np.floor(t);b=np.floor(t)+((f>.72)|((f>.42)&((xx+yy)%2==0)))
    for i,c in enumerate(pal):cv.m(M&(np.broadcast_to(b,M.shape)==i),x,y,c)
    cv.m(M&~sh(M,0,1),x,y,'#ffffff')              # lit top edges
    cv.m(M&~sh(M,0,-1),x,y,edge)                  # shaded bottom edges
def disc(cv,cx,cy,r,cols,top=None):
    yy,xx=np.mgrid[:cv.h,:cv.w];d=np.hypot(xx-cx,yy-cy)
    for k,c in cols:
        q=d<=r*k
        if top is not None:q&=yy<top
        cv.m(q,0,0,c)
def burst(cv,cx,cy,r0,r1,r2,n,cols,w=4.2,lo=0):
    # n evenly spaced clean triangles over the top half, mirrored exactly
    im=Image.new('1',(cv.w,cv.h));d=ImageDraw.Draw(im);im2=Image.new('1',(cv.w,cv.h));d2=ImageDraw.Draw(im2)
    for i in range(n):
        t=lo+(math.pi-2*lo)*i/(n-1);L_=r1 if i%2==0 else r2;q=w if i%2==0 else w*.72
        c,k=math.cos(t),-math.sin(t)
        for D,qq,LL in((d,q,L_),(d2,q*.45,L_-3)):
            D.polygon([(cx+c*r0-k*qq,cy+k*r0+c*qq),(cx+c*r0+k*qq,cy+k*r0-c*qq),(cx+c*LL,cy+k*LL)],fill=1)
    for I,c in((im,cols[0]),(im2,cols[1])):
        a=np.array(I);a[:,cx+1:]=a[:,2*cx-np.arange(cx+1,cv.w)];cv.m(a,0,0,c)
WS=('#c65a2e','#8a3239');IS=('#5560ae','#39397f')

NAME='SURYANaUT';X,Y0=8,22
def flame(cv,x,long):
    for i,(hw,c) in enumerate([(4,'#fff3c4')]*4+[(4,'#ffcf5e')]*4+[(3,'#ff9d3a')]*(4 if long else 3)+[(2,'#f0683a')]*(4 if long else 2)+[(1,'#c2413c')]*(4 if long else 2)):
        cv.a[Y0+15+i,x+13-hw:x+13+hw]=(*hx(c),255)
def layers():
    m,pos=word(NAME);W,Hh=m.shape[1]+2*X,Y0+H+12;out=[]
    sun=C(W,Hh);ux=X+pos[1]+12
    burst(sun,ux,Y0,13,20,17,5,('#ff8a38','#ffd06a'),2.6,.5)
    disc(sun,ux,Y0,10.5,[(1,'#f0683a'),(.86,'#ff9440'),(.68,'#ffc557'),(.42,'#fff0b0')],top=Y0+1)
    L_=[]
    for i,(c,p) in enumerate(zip(NAME,pos)):
        cv=C(W,Hh);g=np.zeros_like(m);g[:,p:p+L[c].shape[1]]=L[c]
        letters(cv,g,X,Y0,*((WARM,'#d9622f',WS) if i<5 else (ICE,'#5d6fc0',IS)))
        if c=='a':
            disc(cv,X+p+12.5,Y0+8,4.3,[(1,'#2a2c66'),(.72,'#59d8e6')]);cv.a[Y0+6,X+p+11]=(255,255,255,255)
        L_.append(cv.a)
    # a letter's dark outline never covers its neighbour
    ol=np.array((*hx('#150f33'),255));bod=[(a[...,3]>0)&~(a==ol).all(-1) for a in L_]
    for i,a in enumerate(L_):
        for k in(i-1,i+1):
            if 0<=k<9:a[(a==ol).all(-1)&bod[k]]=0
    f=[]
    for lg in(1,0):
        cv=C(W,Hh);flame(cv,X+pos[6],lg);f.append(cv.a)
    return W,Hh,sun.a,L_,f
def cut(a):
    im=Image.fromarray(a,'RGBA');b=im.getbbox();return im.crop(b),b
def uri(im):
    f=io.BytesIO();im.quantize(48,method=2).save(f,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
def tag(a,ox=0,oy=0,cls=''):
    im,b=cut(a);return f'<img{cls} alt="" src="{uri(im)}" style="--x:{b[0]-ox};--y:{b[1]-oy};--w:{im.width}">',b
W,Hh,sun,L_,fl=layers()
full_=Image.new('RGBA',(W,Hh))
for a in[sun]+L_+fl[:1]:full_.alpha_composite(Image.fromarray(a,'RGBA'))
bb=full_.getbbox();full_=full_.crop(bb)
if __name__=='__main__':
    full_.resize((full_.width*6,full_.height*6),0).save('art/suryanaut-logo.png')
    o0,o1=bb[:2];im,b=cut(sun)
    h=f'<h1 aria-label="Suryanaut" style="--W:{full_.width};--H:{full_.height}"><b style="--x:{b[0]-o0};--y:{b[1]-o1};--w:{im.width};--h:{im.height}"><img alt="" src="{uri(im)}" style="--x:0;--y:0;--w:{im.width}"></b>'
    for i,a in enumerate(L_):
        im,b=cut(a);h+=f'<i style="--x:{b[0]-o0};--y:{b[1]-o1};--w:{im.width};--h:{im.height}"><img alt="" src="{uri(im)}" style="--x:0;--y:0;--w:{im.width}">'
        if i==6:h+=''.join(tag(f,b[0],b[1],' class="f"')[0] for f in fl)
        h+='</i>'
    h+='</h1>'
    s=open(sys.argv[1]).read();s,n=re.subn(r'<h1 aria-label=.*?</h1>',lambda _:h,s,count=1);assert n==1;open(sys.argv[1],'w').write(s);print(full_.size,len(h),'chars')
