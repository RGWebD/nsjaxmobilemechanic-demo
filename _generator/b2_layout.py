from b1_core import *
NAV = [('Services','services/'),('Our work','work/'),('About','about/'),('Reviews','reviews/'),('FAQ','faq/'),('Contact','contact/')]
def org_schema():
    return {
     "@context":"https://schema.org","@type":"AutoRepair","@id":BASE+"#business","name":NAME,"alternateName":[LOGO_NAME,"NorthJax Mobile Mechanic"],
     "url":BASE,"telephone":"+1-904-934-4230","image":BASE+"assets/og.jpg","logo":BASE+"assets/brand/png/nsjax-icon-dark.png",
     "description":OWNER_DESC,"slogan":TAGLINE,
     "address":{"@type":"PostalAddress","addressLocality":"Jacksonville","addressRegion":"FL","addressCountry":"US"},
     "areaServed":[{"@type":"City","name":"Jacksonville","containedInPlace":{"@type":"State","name":"Florida"}},{"@type":"City","name":"Callahan","containedInPlace":{"@type":"State","name":"Florida"}}],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT,"bestRating":5},
     "review":[{"@type":"Review","author":{"@type":"Person","name":r['name']},"reviewBody":r['text'],"reviewRating":{"@type":"Rating","ratingValue":r['stars'],"bestRating":5}} for r in REVIEWS if r['src']=='Google'],
     "sameAs":[GBP],"hasMap":GBP,
     "knowsAbout":[s['name'] for s in SERVICES],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Mobile auto repair services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+f"services/{s['slug']}/"}} for s in SERVICES]},
    }
def crumbs_schema(trail):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(trail)]}
def faq_schema(faqs):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
def head(path, title, desc, schemas, og='og.jpg'):
    url = BASE+path
    s = ''.join(ld(x) for x in schemas)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="noindex, nofollow"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/{og}"><meta property="og:site_name" content="{E(NAME)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}assets/{og}">
<meta name="theme-color" content="#0A0B0D"><link rel="icon" href="{R}favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="{R}assets/brand/nsjax-favicon.svg"><link rel="apple-touch-icon" href="{R}assets/brand/png/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&family=Inter:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/styles.css">{s}</head>'''
def header(active=''):
    links = ''
    for n,u in NAV:
        cur = ' aria-current="page"' if active==u else ''
        if u=='services/':
            dd = ''.join(f'<a href="{R}services/{s["slug"]}/">{ic(s["icon"])}<span>{E(s["nav"])}</span></a>' for s in SERVICES)
            links += f'<div class="dd"><a href="{R}services/"{cur}>Services</a><button class="dd-btn" aria-expanded="false" aria-label="Show services">{ic("chev")}</button><div class="dd-panel">{dd}<a class="dd-all" href="{R}services/">All services {ic("arrow")}</a></div></div>'
        else: links += f'<a href="{R}{u}"{cur}>{n}</a>'
    mob = ''.join(f'<a href="{R}{u}">{n}</a>' for n,u in NAV)
    msv = ''.join(f'<a class="msv" href="{R}services/{s["slug"]}/">{E(s["nav"])}</a>' for s in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="hdr"><div class="hdr-in"><a class="brand" href="{R}" aria-label="{E(NAME)} home"><img src="{R}assets/brand/nsjax-lockup-notag-dark.svg" alt="{E(NAME)} logo" width="200" height="44"></a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hdr-cta"><span class="open247"><i></i>Open 24 hours</span>{btn_call('btn call sm', 'Call')}</div>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div>
<div class="mnav" id="mnav" hidden><div class="mnav-in">{mob}<div class="mnav-sv"><p>Services</p>{msv}</div><div class="mnav-cta">{btn_call()}{btn_text()}</div></div></div></header>'''
def footer():
    sv = ''.join(f'<li><a href="{R}services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in SERVICES)
    pg = ''.join(f'<li><a href="{R}{u}">{n}</a></li>' for n,u in [('Home','')]+NAV)
    return f'''<footer class="foot"><div class="wrap foot-grid">
<div class="foot-brand"><img src="{R}assets/brand/nsjax-stacked-dark.svg" alt="{E(NAME)} logo" width="260" height="170" loading="lazy"><p class="foot-tag">{TAGLINE}.</p><p class="vet">{ic('flag')} Veteran-owned</p></div>
<div><h2>Services</h2><ul>{sv}</ul></div>
<div><h2>Pages</h2><ul>{pg}</ul></div>
<div class="foot-nap"><h2>Reach us</h2><p class="fn-name"><strong>{E(NAME)}</strong><br>Mobile auto repair, {AREA_LINE}</p>
<p><a href="{TEL}">{ic('phone')} {PHONE}</a></p><p>{ic('clock')} Open 24 hours, 7 days a week</p><p>{ic('pin')} We come to you: home, work or roadside</p>
<p class="foot-gbp">{gbp_link(f'Google reviews · {RATING} ★ ({RCOUNT})')}</p></div></div>
<div class="wrap foot-bot"><p>© 2026 {E(NAME)}. All rights reserved.</p><p>Design preview by <a href="https://rgwebd.com/" target="_blank" rel="noopener">RGWebD</a></p></div></footer>
<div class="mbar" aria-label="Quick contact">{btn_call('btn call', 'Call now')}{btn_text('btn ghost','Text')}</div>
<aside class="demo" aria-label="Design preview notice"><a href="https://rgwebd.com/" target="_blank" rel="noopener">Design preview by RGWebD</a><button class="demo-x" aria-label="Dismiss preview notice">×</button></aside>
<script src="{R}assets/main.js" defer></script>'''
def page(path, title, desc, body, schemas, active='', bodycls='', pre=None):
    depth = path.count('/')
    pre = '../'*depth if pre is None else pre
    h = head(path, title, desc, schemas) + f'<body class="{bodycls}">' + header(active) + f'<main id="main">{body}</main>' + footer() + '</body></html>'
    return h.replace(R, pre)
def crumbs(trail):
    items = ''.join((f'<li><a href="{R}{u}">{E(n)}</a></li>' if i < len(trail)-1 else f'<li aria-current="page">{E(n)}</li>') for i,(n,u) in enumerate(trail))
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'
def phero(trail, kicker, h1, lead, photo=None, art=None, ctas=True):
    vis = f'<div class="ph-photo">{img(photo, "", "(max-width: 900px) 100vw, 48vw", eager=True)}<span class="ph-glow" aria-hidden="true"></span></div>' if photo else (art or '')
    cta = f'<div class="ctas">{btn_call()}{btn_text()}</div>' if ctas else ''
    return f'''<section class="phero"><div class="streaks" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap phero-grid"><div class="ph-copy">{crumbs(trail)}<p class="kicker">{kicker}</p><h1 class="split">{h1}</h1><p class="lead">{lead}</p>{cta}</div><div class="ph-vis">{vis}</div></div></section>'''
def cta_band(h='Car acting up? Call it in.', p=None):
    p = p or f'Open 24 hours. We come to your home, your workplace or the roadside, anywhere in {AREA_LINE}.'
    return f'''<section class="ctaband"><div class="cb-bg" aria-hidden="true"><span class="cb-word">BRAKE OUT</span><span class="cb-word o">STRUT YOUR STUFF</span></div><div class="wrap cb-in" data-r><h2>{h}</h2><p>{p}</p><div class="ctas">{btn_call('btn call xl')}{btn_text('btn ghost xl','Text us')}</div><p class="cb-note">{ic('flag')} Veteran-owned · {ic('clock')} Open 24 hours</p></div></section>'''
