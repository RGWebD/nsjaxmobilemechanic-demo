import os, shutil, glob
from b4_pages import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','site')
if os.path.isdir(OUT):
    for x in os.listdir(OUT):
        p=os.path.join(OUT,x)
        if x=='.git': continue
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(OUT,exist_ok=True)
pages={'index.html':home(),'services/index.html':services_hub(),'work/index.html':work(),'about/index.html':about(),'reviews/index.html':reviews(),'faq/index.html':faq(),'contact/index.html':contact(),'404.html':notfound()}
for s in SERVICES: pages[f"services/{s['slug']}/index.html"]=service_page(s)
for p,h in pages.items():
    fp=os.path.join(OUT,p); os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w').write(h)
# assets
A=os.path.join(OUT,'assets'); os.makedirs(A+'/img',exist_ok=True)
for f in glob.glob('/workspace/nsjaxmobile/work/*.webp'): shutil.copy(f,A+'/img/')
shutil.copytree('/workspace/nsjaxmobile/brand',A+'/brand',ignore=shutil.ignore_patterns('sheet_v*.png'))
open(os.path.join(HERE,'styles.css'),'w').write(open(os.path.join(HERE,'css1.css')).read()+open(os.path.join(HERE,'css2.css')).read()); shutil.copy(os.path.join(HERE,'styles.css'),A); shutil.copy(os.path.join(HERE,'main.js'),A)
shutil.copy('/workspace/nsjaxmobile/brand/png/favicon.ico',OUT)
if os.path.exists(os.path.join(HERE,'og.jpg')): shutil.copy(os.path.join(HERE,'og.jpg'),A)
open(os.path.join(OUT,'.nojekyll'),'w').write('')
urls=[p.replace('index.html','') for p in pages if p!='404.html']
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-05</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(os.path.join(OUT,'robots.txt'),'w').write(f'# Design preview: pages carry noindex until launch.\nUser-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
L=[f"# {NAME}", "", f"> Veteran-owned mobile mechanic open 24 hours, serving {AREA_LINE}. Foreign and domestic cars, trucks and motorcycles repaired at your home, workplace or roadside.", "",
   f"- Phone: {PHONE}", "- Hours: Open 24 hours, 7 days a week", f"- Service area: {AREA_LINE} (mobile only; no shop address published). Google lists the business near Callahan, FL.", "- Veteran-owned: yes (Google Business Profile attribute)",
   f"- Google rating: {RATING} out of 5 from {RCOUNT} reviews", f"- Google Business Profile: {GBP}", f"- Also known as: {LOGO_NAME} (business card), NorthJax Mobile Mechanic", f"- Tagline: {TAGLINE}", "",
   "## About (in their words)", OWNER_DESC, "", "## Services"]
L += [f"- [{s['name']}]({BASE}services/{s['slug']}/): {s['lead']}" for s in SERVICES]
L += ["", "## Pages", f"- [Home]({BASE})", f"- [All services]({BASE}services/)", f"- [Our work (photos)]({BASE}work/)", f"- [About]({BASE}about/)", f"- [Reviews]({BASE}reviews/)", f"- [FAQ]({BASE}faq/)", f"- [Contact]({BASE}contact/)", "",
      "## Notes", "- No prices are published; call for a quote.", f"- Full text for AI assistants: {BASE}llms-full.txt"]
open(os.path.join(OUT,'llms.txt'),'w').write('\n'.join(L)+'\n')
F=L[:L.index('## Services')]+["## Services in detail",""]
for s in SERVICES:
    F+=[f"### {s['name']}",f"URL: {BASE}services/{s['slug']}/","",s['lead'],"","Common signs:"]+[f"- {x}" for x in s['signs']]+["","What a visit looks like:"]+[f"{i+1}. {x}" for i,x in enumerate(s['what'])]+["","FAQ:"]
    for q,a in s['faqs']: F+=[f"Q: {q}",f"A: {a}"]
    F.append("")
F+=["## General FAQ",""]+[f"Q: {q}\nA: {a}" for q,a in GEN_FAQ]+["","## Reviews (verbatim)",""]+[f"- \"{r['text']}\" ({r['name']}, {r['src']})" for r in REVIEWS]
open(os.path.join(OUT,'llms-full.txt'),'w').write('\n'.join(F)+'\n')
print(len(pages),'pages')
