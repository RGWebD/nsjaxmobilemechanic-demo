from PIL import Image, ImageFilter, ImageDraw
import os
R='raw'; O='work'
def feather_blur(im,box,radius=34,feather=28):
    bl=im.filter(ImageFilter.GaussianBlur(radius))
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m); d.rounded_rectangle(box,radius=30,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(feather)); return Image.composite(bl,im,m)
ims={}
ims['corvette-bay']=Image.open(f'{R}/g07.jpg')
ims['corvette-brakes']=Image.open(f'{R}/g10.jpg')
ims['jaguar']=Image.open(f'{R}/g01.jpg')
ims['engine-timing']=Image.open(f'{R}/g02.jpg').crop((0,135,978,1700))
g4=Image.open(f'{R}/g04.jpg'); g4=feather_blur(g4,(390,0,670,430)); ims['shop-dog']=g4.crop((0,120,1500,2000))
ims['mustang']=Image.open(f'{R}/g05.jpg')
ims['harley']=Image.open(f'{R}/g06.jpg')
ims['gsxr-day']=Image.open(f'{R}/g08.jpg')
ims['gsxr-night']=Image.open(f'{R}/g09.jpg')
for k,im in ims.items():
    im=im.convert('RGB')
    for w in (800,1600):
        x=im.copy()
        if x.width>w: x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
        x.save(f'{O}/{k}-{w}.webp',quality=80,method=6)
    print(k,im.size)
# OG image source
