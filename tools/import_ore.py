"""Turns Boss's ore drawing into rows for index.html and a clean 36x40 PNG.
usage: python3 tools/import_ore.py drawing.png art/frost-iron.png"""
import sys
from PIL import Image
src,out=sys.argv[1:3];i=Image.open(src).convert('RGBA');z=i.width//40 if i.width%40==0 else i.width//36
w,h=i.width//z,i.height//z;P={(x,y):i.getpixel((x*z+z//2,y*z+z//2)) for x in range(w) for y in range(h)}
for x in range(i.width):
    for y in range(i.height):assert i.getpixel((x,y))==P[x//z,y//z],'not on the grid'
q=[p for p in P if p[0] in(0,w-1) or p[1] in(0,h-1)];bg=P[0,0]     # the backdrop, from the edges inward
while q:
    p=q.pop()
    if P.get(p) in(None,(0,0,0,0)) or P[p]!=bg:continue
    P[p]=(0,0,0,0);q+=[(p[0]+a,p[1]+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
s=[p for p in P if P[p][3]];x0,x1=min(p[0] for p in s),max(p[0] for p in s);y1=max(p[1] for p in s);dx=(36-(x1-x0+1))//2-x0;dy=34-y1
C=[];o=Image.new('RGBA',(36,40));rows=[['.']*36 for _ in range(40)]
for (x,y) in sorted(s,key=lambda p:(p[1],p[0])):
    c=P[x,y]
    if c not in C:C.append(c)
    o.putpixel((x+dx,y+dy),c);rows[y+dy][x+dx]=str(C.index(c))
o.save(out);print(['#%02x%02x%02x'%c[:3] for c in C]);print(min(p[1] for p in s)+dy);print('/'.join(''.join(r).rstrip('.') for r in rows))
