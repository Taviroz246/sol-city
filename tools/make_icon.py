"""Draws the app icon on a 36x36 grid: the Sun behind Boss's Frost Iron. Needs Pillow."""
import pathlib
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[1]
i=Image.new('RGBA',(36,36));sky=['#17153a','#1f1a45','#2b2050','#3d2757','#55305a']
h=lambda c:tuple(int(c[k:k+2],16) for k in(1,3,5))+(255,)
for y in range(36):
    for x in range(36):
        d=((x-17.5)**2+(y-14)**2)**.5
        c=sky[min(4,y//6)]
        if d<14.5:c='#7a3c4e'
        if d<12.5:c='#d9742a'
        if d<11:c='#ffb347'
        if d<8.5:c='#ffd98a'
        if y>=29:c='#3c2744' if y>29 else '#6a4358'
        i.putpixel((x,y),h(c))
for x,y in((3,4),(31,3),(5,13),(33,11)):i.putpixel((x,y),h('#eafcff'))
o=Image.open(R/'art/frost-iron.png').convert('RGBA');o=o.crop(o.getbbox());i.alpha_composite(o,((36-o.width)//2,32-o.height))
b=i.convert('RGB').resize((1152,1152),0)
i.convert('RGB').resize((180,180),0).save(R/'icons/icon-180.png')
for n in(192,512):b.resize((n,n),Image.LANCZOS).save(R/f'icons/icon-{n}.png')
b.resize((32,32),Image.LANCZOS).save(R/'icons/favicon-32.png')
