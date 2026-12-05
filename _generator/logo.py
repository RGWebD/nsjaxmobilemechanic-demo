import io, math
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from pathlib import Path
import cairosvg
from PIL import Image, ImageDraw, ImageFont
G='/usr/share/fonts/truetype/sand-box/google/'; B=Path('/workspace/nsjaxmobile/brand'); P=B/'png'
def inst(path,loc):
    f=instancer.instantiateVariableFont(TTFont(G+path),loc); b=io.BytesIO(); f.save(b); b.seek(0); return TTFont(b)
FW=inst('Archivo/Archivo-VariableFont_wdth,wght.ttf',{'wdth':125,'wght':800})
FM=inst('Archivo/Archivo-VariableFont_wdth,wght.ttf',{'wdth':125,'wght':600})
FT=inst('Archivo/Archivo-VariableFont_wdth,wght.ttf',{'wdth':112,'wght':500})
def text(f,s,x,base,cap,track=0):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); capH=f['OS/2'].sCapHeight; sc=cap/capH; out=[]; cx=x
    for ch in s:
        n=cm[ord(ch)]; sp=SVGPathPen(gs); gs[n].draw(TransformPen(sp,(sc,0,0,-sc,cx,base))); out.append(sp.getCommands()); cx+=gs[n].width*sc+track
    return ' '.join(out),cx-track
def width(f,s,cap,track=0): return text(f,s,0,0,cap,track)[1]
INK='#0A0B0D'; RED='#E3141B'; RED2='#FF3B30'; SILVER='#C9CDD3'; CHALK='#F2F3F5'; STEEL='#2A2E35'
# ---- car silhouette, facing right, 240 x 72 box, ground y=70
BODY=('M10 58 C7 54 6 49 7 45 L9 41 C10 38 13 36 17 35 '      # rear face + deck lip
      'C40 30 70 15 104 13 C120 12 134 16 146 25 '               # fastback roof to windshield top
      'C152 29 156 31 164 32 C188 35 210 38 224 42 '             # windshield + long hood
      'C230 44 233 48 233 52 L232 56 C231 59 228 60 224 60 '     # nose
      'L207 60 A19 19 0 0 0 169 60 L83 60 A19 19 0 0 0 45 60 L14 60 C12 60 11 59 10 58 Z')
WIN='M34 36 C55 28 80 19 104 18 C118 17.5 130 21 139 28 L141 31 L38 38 Z'
SHOULDER='M16 43 C60 40 140 40 226 46'
ROOFLINE='M17 35 C40 30 70 15 104 13 C120 12 134 16 146 25 C152 29 156 31 164 32 C188 35 210 38 224 42'
TAIL='M7.5 44 L22 40.5 L24 43 L9 47.5 Z'   # LED blade on the rear quarter
def wheels(c,rim):
    return ''.join(f'<circle cx="{x}" cy="61" r="15.5" fill="{c}"/><circle cx="{x}" cy="61" r="8" fill="none" stroke="{rim}" stroke-width="2.4"/>' for x in (64,188))
def car(body,win,hi,tyre,rim,glow=True,uid='a'):
    g=f'<defs><linearGradient id="bd{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{body[0]}"/><stop offset="1" stop-color="{body[1]}"/></linearGradient>'
    g+=f'<linearGradient id="rl{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{hi}" stop-opacity=".15"/><stop offset=".45" stop-color="{hi}"/><stop offset="1" stop-color="{hi}" stop-opacity=".1"/></linearGradient>'
    g+=f'<radialGradient id="gl{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{RED2}" stop-opacity=".55"/><stop offset="1" stop-color="{RED2}" stop-opacity="0"/></radialGradient></defs>'
    s=g+wheels(tyre,rim)+f'<path d="{BODY}" fill="url(#bd{uid})"/>'
    if win: s+=f'<path d="{WIN}" fill="{win}"/>'
    s+=f'<path d="{ROOFLINE}" fill="none" stroke="url(#rl{uid})" stroke-width="2" stroke-linecap="round"/>'
    s+=f'<path d="{SHOULDER}" fill="none" stroke="url(#rl{uid})" stroke-width="1.3" stroke-linecap="round" opacity=".8"/>'
    if glow: s+=f'<g class="tlg"><ellipse cx="14" cy="43" rx="30" ry="13" fill="url(#gl{uid})"/><ellipse cx="14" cy="43" rx="16" ry="7" fill="url(#gl{uid})"/></g>'
    s+=f'<path class="tl" d="{TAIL}" fill="{RED}"/><path d="M9 44.6 L21 41.8" stroke="#FFB4B0" stroke-width=".9" stroke-linecap="round"/>'
    return s
def car_mono(c): return f'<circle cx="64" cy="61" r="15.5" fill="{c}"/><circle cx="188" cy="61" r="15.5" fill="{c}"/><path d="{BODY}" fill="{c}"/>'
CAR_DARK=lambda u: car(('#4A505A','#121418'),'#060708',SILVER,'#050506','#5A6069',True,u)   # for dark backgrounds
CAR_LIGHT=lambda u: car(('#2B2F36',INK),'#4A5059','#E9ECEF',INK,'#8A9099',False,u)          # for light backgrounds
def svg(vb,w,h,body,label='NS Jax Mobile Mechanic'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-label="{label}">{body}</svg>'
# ---- wordmark
CAP=40
pNS,_=text(FW,'NS JAX',0,CAP,CAP,track=5)
wNS=width(FW,'NS JAX',CAP,5)
pMM,_=text(FM,'MOBILE MECHANIC',0,0,CAP*.42,track=6.2)
wMM=width(FM,'MOBILE MECHANIC',CAP*.42,6.2)
TAG='BRAKE OUT AND STRUT YOUR STUFF'
def tagline(cap,W):
    n=len(TAG)-1; base=width(FT,TAG,cap,0); tr=(W-base)/n
    return text(FT,TAG,0,0,cap,tr)[0]
# horizontal lockup: car left, text right
def lockup(dark=True,tag=True,uid='h'):
    fg=CHALK if dark else INK; sub=SILVER if dark else '#4A5059'
    W=max(wNS,wMM)
    # scale MOBILE MECHANIC to wNS
    smm=wNS/wMM
    s=f'<g transform="translate(0 4) scale(.80)">{CAR_DARK(uid) if dark else CAR_LIGHT(uid)}</g>'
    x0=210
    s+=f'<g transform="translate({x0} 4)"><path d="{pNS}" fill="{fg}"/>'
    s+=f'<rect x="0" y="{CAP+9}" width="{wNS*.18:.1f}" height="3.2" fill="{RED}"/><rect x="{wNS*.18+4:.1f}" y="{CAP+9}" width="{wNS*.82-4:.1f}" height="3.2" fill="{fg}" opacity=".22"/>'
    s+=f'<g transform="translate(0 {CAP+19+CAP*.42}) scale({smm:.4f} 1)"><path d="{pMM}" fill="{fg}"/></g>'
    h=CAP+19+CAP*.42
    if tag:
        s+=f'<g transform="translate(0 {h+15})"><path d="{tagline(7.2,wNS)}" fill="{sub}"/></g>'; h+=15
    s+='</g>'
    return s, x0+wNS, h+8
def stacked(dark=True,tag=True,uid='s'):
    fg=CHALK if dark else INK; sub=SILVER if dark else '#4A5059'
    smm=wNS/wMM; cw=240*(wNS/240)*1.0
    sc=wNS/240
    s=f'<g transform="scale({sc:.4f})">{CAR_DARK(uid) if dark else CAR_LIGHT(uid)}</g>'
    y=78*sc+10
    s+=f'<g transform="translate(0 {y})"><path d="{pNS}" fill="{fg}"/></g>'
    y+=CAP+10
    s+=f'<rect x="0" y="{y}" width="{wNS*.18:.1f}" height="3.2" fill="{RED}"/><rect x="{wNS*.18+4:.1f}" y="{y}" width="{wNS*.82-4:.1f}" height="3.2" fill="{fg}" opacity=".22"/>'
    y+=10+CAP*.42
    s+=f'<g transform="translate(0 {y}) scale({smm:.4f} 1)"><path d="{pMM}" fill="{fg}"/></g>'
    if tag:
        y+=16; s+=f'<g transform="translate(0 {y})"><path d="{tagline(7.2,wNS)}" fill="{sub}"/></g>'
    return s, wNS, y+4
pN2,wN2=text(FW,'NS',0,0,100,track=6)
def icon(dark=True,uid='i'):
    bg=INK if dark else CHALK; fg=CHALK if dark else INK; arc=SILVER if dark else '#5A6069'
    s=f'<defs><radialGradient id="ig{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{RED2}" stop-opacity=".6"/><stop offset="1" stop-color="{RED2}" stop-opacity="0"/></radialGradient></defs>'
    s+=f'<rect width="256" height="256" rx="48" fill="{bg}"/>'
    if not dark: s+=f'<rect x="2" y="2" width="252" height="252" rx="46" fill="none" stroke="#D5D8DD" stroke-width="4"/>'
    if dark: s+=f'<rect x="1.5" y="1.5" width="253" height="253" rx="46.5" fill="none" stroke="#2A2E35" stroke-width="3"/>'
    s+=f'<g transform="translate(16 28) scale(.94)">{CAR_DARK(uid) if dark else CAR_LIGHT(uid)}</g>'
    sc=180/wN2
    s+=f'<g transform="translate(38 190) scale({sc:.4f})"><path d="{pN2}" fill="{fg}"/></g>'
    if dark: s+=f'<ellipse cx="80" cy="212" rx="70" ry="22" fill="url(#ig{uid})"/>'
    s+=f'<path d="M38 204 L120 204 L128 218 L46 218 Z" fill="{RED}"/><path d="M134 204 L218 204 L218 218 L142 218 Z" fill="{fg}" opacity=".22"/>'
    return s
def fav(uid='f'):
    s=f'<rect width="64" height="64" rx="13" fill="{INK}"/>'
    sc=52/wN2
    s+=f'<g transform="translate(6 40) scale({sc:.4f})"><path d="{pN2}" fill="{CHALK}"/></g>'
    s+=f'<path d="M6 46 L30 46 L33 52 L9 52 Z" fill="{RED}"/><rect x="35" y="46" width="23" height="6" fill="{CHALK}" opacity=".28"/>'
    return s
if __name__=='__main__':
    out={}
    for d,nm in [(True,'dark'),(False,'light')]:
        body,w,h=lockup(d,True,'h'+nm); out[f'nsjax-lockup-{nm}']=svg(f'-8 -6 {w+16:.1f} {h+12:.1f}',round(w+16),round(h+12),(f'<rect x="-8" y="-6" width="{w+16:.1f}" height="{h+12:.1f}" fill="{INK}"/>' if False else '')+body)
        body,w,h=lockup(d,False,'n'+nm); out[f'nsjax-lockup-notag-{nm}']=svg(f'-8 -6 {w+16:.1f} {h+12:.1f}',round(w+16),round(h+12),body)
        body,w,h=stacked(d,True,'s'+nm); out[f'nsjax-stacked-{nm}']=svg(f'-12 -8 {w+24:.1f} {h+16:.1f}',round(w+24),round(h+16),body)
        out[f'nsjax-icon-{nm}']=svg('0 0 256 256',256,256,icon(d,'i'+nm))
        out[f'nsjax-car-{nm}']=svg('0 8 240 70',240,70,CAR_DARK('c'+nm) if d else CAR_LIGHT('c'+nm))
    out['nsjax-car-mono-black']=svg('0 8 240 70',240,70,car_mono(INK))
    out['nsjax-car-mono-white']=svg('0 8 240 70',240,70,car_mono('#FFFFFF'))
    out['nsjax-favicon']=svg('0 0 64 64',64,64,fav())
    for k,v in out.items(): open(B/f'{k}.svg','w').write(v)
    for k in out:
        w=1600 if 'lockup' in k else (1200 if 'stacked' in k else 512)
        cairosvg.svg2png(url=str(B/f'{k}.svg'),write_to=str(P/f'{k}.png'),output_width=w)
    for s in [16,32,48,180,192,512]:
        src='nsjax-favicon' if s<=48 else 'nsjax-icon-dark'
        cairosvg.svg2png(url=str(B/f'{src}.svg'),write_to=str(P/f'favicon-{s}.png'),output_width=s,output_height=s)
    Image.open(P/'favicon-48.png').save(P/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    print('ok', list(out))
