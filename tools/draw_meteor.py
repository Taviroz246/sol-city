# Meteor Iron in the hand of Boss's Frost Iron: same outline, same three-step light, rounder and darker stone
from PIL import Image,ImageDraw
W,H=36,40;O,A,B,C='0','1','2','4';HI,MD,LO,PIT='3','5','6','7'
PAL=dict(zip('012345678',['#121230','#ffd9b8','#d2663f','#8a4a58','#7e2f2c','#612f42','#3d2034','#a8242c','#ff5a3c']))
def poly(p):
    i=Image.new('1',(W*8,H*8));ImageDraw.Draw(i).polygon([(x*8,y*8) for x,y in p],fill=1);return {(x,y) for x in range(W) for y in range(H) if i.getpixel((x*8+4,y*8+4))}
body=poly([(9,11),(14,8.6),(22,8.6),(28,11),(32,16),(33,23),(31,29),(26,33),(19,34),(10,33),(5,29),(3,22),(4,16)])
N=[  # five lumps, all a different shape
 poly([(9,17),(13,14.6),(17,16),(18,20),(15.5,24),(10,24),(7.6,21)]),
 poly([(20,10.6),(24,10.6),(26.6,13),(25,16),(20.6,16),(18.7,13)]),
 poly([(23.6,19),(28.6,18),(31,21),(30,25.5),(25,26.4),(22.6,23)]),
 poly([(15,26.6),(19.6,25.6),(22,28),(20.4,31.4),(15.6,31.4),(14,29)]),
 poly([(6.6,25.6),(10.4,25.6),(12,28),(10.4,30.6),(7.6,30),(6,28)])]
g={}
ring=lambda s,d=((1,0),(-1,0),(0,1),(0,-1)):{(x+a,y+b) for x,y in s for a,b in d}-s
for p in body:
    x,y=p;v=(y-9)+(x-18)*.28;g[p]=HI if v<5.5 else MD if v<15.5+((x//3)%2)*1.2 else LO
for cx,cy,r in((13,12,1.7),(20.5,21,1.6),(27.5,29,1.5)):
    for p in list(body):
        d=((p[0]-cx)/1.45)**2+(p[1]-cy)**2
        if d<r*r:g[p]='8' if d<.75 else PIT   # still hot inside the craters
        elif d<(r+1)**2 and p[1]>cy and g[p]!=PIT:g[p]=HI if g[p]==MD else MD
# hot cracks between the lumps
for p in((17,10),(16,11),(16,12),(19,18),(20,18),(21,17),(20,24),(21,25),(5,21),(5,22),(6,23),(29,14),(30,15),(12,30),(13,31),(23,30),(24,31)):
    if p in body:g[p]=PIT
edge={p for p in body if ring({p})-body};
for p in ring(body)|edge:g[p]=O
for n in N:
    for p in ring(n)|(ring(ring(n)|n)&{q for q in ring(n)}):g[p]=O
    xs=[a for a,_ in n];ys=[b for _,b in n];cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2;w,h=max(xs)-min(xs)+1,max(ys)-min(ys)+1
    for x,y in n:
        v=(x-cx)/w*.9+(y-cy)/h*1.15;g[x,y]=A if v<-.27 else B if v<.33 else C
rows=[''.join(g.get((x,y),'.') for x in range(W)).rstrip('.') for y in range(H)]
def img(rows):
    i=Image.new('RGBA',(W,H))
    for y,l in enumerate(rows):
        for x,c in enumerate(l):
            if c!='.':i.putpixel((x,y),tuple(bytes.fromhex(PAL[c][1:]))+(255,))
    return i
img(rows).save('art/meteor-iron.png');print('/'.join(rows))
