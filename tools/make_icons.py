# Draws the app icon and splash (a tiny version of the week grid).
from PIL import Image, ImageDraw
import os
os.makedirs('assets', exist_ok=True)
BLOCKS=[(0,0,.16,'#2a2f3c'),(0,.32,.42,'#f2b233'),(0,.48,.82,'#7a4fe0'),(0,.86,1,'#2a2f3c'),
 (1,0,.16,'#2a2f3c'),(1,.32,.42,'#f2b233'),(1,.48,.82,'#7a4fe0'),(1,.86,1,'#2a2f3c'),
 (2,0,.4,'#3b6ef5'),(2,.48,.82,'#7a4fe0'),(2,.86,1,'#2a2f3c'),
 (3,0,.4,'#3b6ef5'),(3,.48,.82,'#7a4fe0'),(3,.86,1,'#2a2f3c'),
 (4,0,.4,'#3b6ef5'),(4,.46,.52,'#f2b233'),(4,.56,.78,'#ff6b86'),(4,.86,1,'#2a2f3c'),
 (5,0,.4,'#3b6ef5'),(5,.46,.56,'#f2b233'),(5,.86,1,'#2a2f3c'),
 (6,0,.4,'#3b6ef5'),(6,.48,.82,'#7a4fe0'),(6,.86,1,'#2a2f3c')]
def bars(size,pad_frac,bg):
    S=size*4;im=Image.new('RGBA',(S,S),bg);d=ImageDraw.Draw(im)
    pad=int(S*pad_frac);W=S-2*pad;gap=W*0.035;cw=(W-gap*6)/7
    for c,a,b,col in BLOCKS:
        x=pad+c*(cw+gap);d.rounded_rectangle([x,pad+a*W+gap*.4,x+cw,pad+b*W-gap*.4],radius=cw*0.28,fill=col)
    return im.resize((size,size),Image.LANCZOS)
bars(1024,.2,'#101218').save('assets/icon-only.png')
bars(1024,.3,(0,0,0,0)).save('assets/icon-foreground.png')
Image.new('RGBA',(1024,1024),'#101218').save('assets/icon-background.png')
for n in ('splash','splash-dark'):
    sp=Image.new('RGBA',(2732,2732),'#101218');ic=bars(700,.08,(0,0,0,0));sp.paste(ic,(1016,1016),ic);sp.save(f'assets/{n}.png')
print('icons ready')
