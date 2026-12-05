import sys
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
P=Path('/workspace/nsjaxmobile/brand/png'); out=sys.argv[1]
S=Image.new('RGB',(1800,1500),(242,243,245)); d=ImageDraw.Draw(S)
d.rectangle((0,0,1800,620),fill=(10,11,13))
def put(name,box,xy):
    im=Image.open(P/name).convert('RGBA'); im.thumbnail(box,Image.LANCZOS); S.paste(im,xy,im); return im.size
put('nsjax-lockup-dark.png',(1100,260),(60,60))
put('nsjax-stacked-dark.png',(520,420),(1220,40))
put('nsjax-icon-dark.png',(200,200),(60,380))
x=300
for s in [16,32,48]:
    im=Image.open(P/f'favicon-{s}.png').convert('RGBA'); S.paste(im,(x,480),im); x+=s+30
big=Image.open(P/'favicon-32.png').convert('RGBA').resize((128,128),Image.NEAREST); S.paste(big,(480,420),big)
put('nsjax-car-dark.png',(500,160),(680,420))
put('nsjax-lockup-light.png',(1100,260),(60,680))
put('nsjax-stacked-light.png',(520,420),(1220,660))
put('nsjax-icon-light.png',(200,200),(60,1000))
put('nsjax-car-mono-black.png',(400,130),(300,1040))
f=ImageFont.truetype('/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf',20)
x=760
for hx,nm in [('#0A0B0D','Midnight ink'),('#E3141B','Taillight red'),('#C9CDD3','Gloss silver'),('#2A2E35','Gunmetal'),('#F2F3F5','Chalk')]:
    d.rounded_rectangle((x,1080,x+180,1160),radius=12,fill=hx,outline=(190,190,190)); d.text((x,1170),nm,fill=(30,30,30),font=f); d.text((x,1196),hx,fill=(90,90,90),font=f); x+=200
d.text((60,1420),'NS Jax Mobile Mechanic · logo system · Archivo Expanded (paths) · RGWebD',fill=(60,60,60),font=f)
S.save(out); print(out)
