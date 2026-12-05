from b3_home import *
def svc_art(s, uid):
    x,y = s['pin']
    pin = f'<g class="cpin on" transform="translate({x} {y})"><circle r="9" class="cp-ring"/><circle r="3.6" class="cp-dot"/></g>'
    return f'<div class="ph-art"><div class="art-ic">{ic(s["icon"])}</div>{car_svg(uid,"carsvg art-car",pin)}<p class="art-cap">{E(s["name"])}</p></div>'
def service_page(s):
    trail = [('Home',''),('Services','services/'),(s['name'],f"services/{s['slug']}/")]
    vis_photo = s['photo']
    hero = phero(trail, f'{ic(s["icon"])} Mobile service', E(s['h1']), E(s['lead']), photo=vis_photo, art=None if vis_photo else svc_art(s, 'h'+s['slug'][:4]))
    signs = ''.join(f'<li data-r>{ic("check")}<span>{E(x)}</span></li>' for x in s['signs'])
    steps = ''.join(f'<li data-r><span class="stp-n">{i+1:02d}</span><p>{E(x)}</p></li>' for i,x in enumerate(s['what']))
    faqs = ''.join(f'<details class="qa" data-r><summary>{E(q)}{ic("chev")}</summary><p>{E(a)}</p></details>' for q,a in s['faqs'])
    rel = ''.join(f'<a class="svc-card tilt" href="{R}services/{r}/"><span class="svc-ic">{ic(SV[r]["icon"])}</span><h3>{E(SV[r]["name"])}</h3><span class="more">Learn more {ic("arrow")}</span></a>' for r in s['related'])
    rv = [r for r in REVIEWS if s['slug'] in r['tags']] or REVIEWS[:1]
    rvh = ''.join(f'<figure class="rv"><blockquote class="rq">“{E(r["text"])}”</blockquote><figcaption><strong>{E(r["name"])}</strong><span>{(stars(r["stars"],"stars sm")+" ") if r["stars"] else ""}{r["src"]} review</span></figcaption></figure>' for r in rv)
    where = ''.join(f'<li>{ic(k)}<span><strong>{t}</strong> {d}</span></li>' for k,t,d in PLACES)
    body = f'''{hero}
<section class="sec"><div class="wrap two"><div data-r><p class="kicker">Quick answer</p><h2>Do you do {E(s['name'].lower())} on-site?</h2><p class="answer">Yes. {E(s['name'])} {"are" if s['name'].endswith('s') else "is"} on {E(NAME)}'s service list, and we do the work wherever your vehicle is: at home, at work or on the roadside in {AREA_LINE}. We're open 24 hours.</p><ul class="where">{where}</ul></div>
<div class="signs-card" data-r><h2>Signs you may need this</h2><ul class="signs">{signs}</ul><p class="small">General warning signs only. Every vehicle is different, so call and describe what yours is doing.</p></div></div></section>
<section class="sec steps-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">How it goes</p><h2>What a mobile {E(s['nav'].lower())} visit looks like</h2></div><ol class="steps">{steps}</ol></div></section>
<section class="sec"><div class="wrap two"><div><div class="sec-head" data-r><p class="kicker">Questions</p><h2>{E(s['name'])} FAQ</h2></div><div class="qas">{faqs}</div></div><div class="rv-col" data-r><p class="kicker">From a customer</p>{rvh}{gbp_link(f'{RATING} ★ · {RCOUNT} Google reviews','gbp pill')}</div></div></section>
<section class="sec rel"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Related</p><h2>Other services</h2></div><div class="svc-grid three">{rel}</div></div></section>
{cta_band(f'Need {s["nav"].lower()}? Call it in.')}'''
    schemas = [{"@context":"https://schema.org","@type":"Service","name":s['name'],"serviceType":s['name'],"description":s['lead'],"url":BASE+f"services/{s['slug']}/","provider":{"@id":BASE+"#business","@type":"AutoRepair","name":NAME,"telephone":"+1-904-934-4230"},"areaServed":[{"@type":"City","name":"Jacksonville"},{"@type":"City","name":"Callahan"}],"hoursAvailable":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}},
               faq_schema(s['faqs']), crumbs_schema(trail)]
    title = f"Mobile {s['name']} in Jacksonville, FL | {NAME}"
    desc = f"{s['lead']} Call {PHONE}."[:300]
    return page(f"services/{s['slug']}/", title, desc, body, schemas, 'services/')
def services_hub():
    trail=[('Home',''),('Services','services/')]
    cards = ''.join(f'<a class="hub-card tilt" href="{R}services/{s["slug"]}/" data-r><div class="hub-vis">{img(s["photo"], "", "(max-width: 800px) 100vw, 33vw") if s["photo"] else svc_art(s,"c"+s["slug"][:4])}</div><div class="hub-tx"><span class="svc-ic">{ic(s["icon"])}</span><h2>{E(s["name"])}</h2><p>{E(s["lead"])}</p><span class="more">Learn more {ic("arrow")}</span></div></a>' for s in SERVICES)
    body = f'''{phero(trail, 'Services', 'Mobile auto repair services', f'Everything on our list, done where your vehicle sits. {E(OWNER_DESC.split(". ")[2])}.', photo='gsxr-night')}
<section class="sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Quick answer</p><h2>What does {E(NAME)} fix?</h2><p class="sec-lead answer">Diagnostics, alternators, starters, batteries, brakes, water pumps, belts, tune-ups and routine maintenance on foreign and domestic cars, trucks and motorcycles, at your home, workplace or roadside location.</p></div><div class="hub">{cards}</div></div></section>
<section class="sec sym-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Not sure?</p><h2>Match the symptom to the service</h2></div>{symptoms_panel('hubsym')}</div></section>{cta_band()}'''
    schemas=[{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+f"services/{s['slug']}/","name":s['name']} for i,s in enumerate(SERVICES)]},crumbs_schema(trail)]
    return page('services/', f'Mobile Auto Repair Services in Jacksonville | {NAME}', 'Diagnostics, alternators, starters, batteries, brakes, water pumps, belts, tune-ups and routine maintenance, done at your home, work or roadside. Open 24 hours.', body, schemas, 'services/')
GALLERY=['corvette-bay','corvette-brakes','jaguar','engine-timing','mustang','gsxr-day','gsxr-night','harley','shop-dog']
def work():
    trail=[('Home',''),('Our work','work/')]
    items=''.join(f'<button class="gi" data-full="{R}assets/img/{k}-1600.webp" data-alt="{E(PH[k][0])}" aria-label="Open photo: {E(PH[k][0])}">{img(k,"", "(max-width: 700px) 50vw, 33vw")}</button>' for k in GALLERY)
    body=f'''{phero(trail,'Gallery','Our work, wherever it was parked', 'Real jobs: sports cars, sedans, a Ford V8 timing job and plenty of motorcycles.', photo=None, art=f'<div class="ph-art big">{car_svg("wk","carsvg art-car")}</div>')}
<section class="sec"><div class="wrap"><div class="gal">{items}</div><p class="center small">Tap a photo to view it larger. {gbp_link('More photos on Google')}</p></div></section>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">‹</button><img alt=""><button class="tlb-n" aria-label="Next photo">›</button></div>{cta_band()}'''
    return page('work/', f'Our Work: Mobile Repair Photos | {NAME}', 'Photos of real mobile repair jobs by North Jax Mobile Mechanic: Corvette brakes, Jaguar engine bay, Ford 5.4L timing, motorcycles and more.', body, [crumbs_schema(trail)], 'work/')
def about():
    trail=[('Home',''),('About','about/')]
    body=f'''{phero(trail,'About us','Veteran-owned mobile auto repair', f'{E(NAME)} brings the repair to you, 24 hours a day, anywhere in {AREA_LINE}.', photo='shop-dog')}
<section class="sec"><div class="wrap two"><div data-r><p class="kicker">In our words</p><h2>Who we are</h2><p class="answer">{E(OWNER_DESC)}</p><p>Our business card says it best: <strong>{TAGLINE}.</strong> Yes, the pun is on purpose.</p></div>
<div class="vet-card" data-r><div class="vet-ic">{ic('flag')}</div><h2>Veteran-owned</h2><p>{E(NAME)} is a veteran-owned business. One customer summed it up: “Very affordable labor and veteran so please support.”</p></div></div></section>
<section class="sec places-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">How mobile works</p><h2>Three ways we meet you</h2></div><div class="places">{''.join(f'<article class="place" data-r>{ic(k)}<h3>{t}</h3><p>{d}</p></article>' for k,t,d in PLACES)}</div></div></section>
<section class="sec veh-sec"><div class="wrap two"><div data-r><p class="kicker">Vehicles</p><h2>Foreign and domestic, four wheels or two</h2><p>We service foreign and domestic cars, trucks, and motorcycles. Our Google photos show the range: a Corvette, a Jaguar, a Fox-body Mustang, a Ford V8 on the stand, a Harley and a Suzuki GSX-R.</p><a class="btn line" href="{R}work/">See our work {ic('arrow')}</a></div><div class="stack2" data-r>{img('gsxr-day','', '(max-width: 900px) 100vw, 45vw')}{img('jaguar','', '(max-width: 900px) 100vw, 45vw')}</div></div></section>{cta_band()}'''
    return page('about/', f'About Us: Veteran-Owned Mobile Mechanic | {NAME}', f'{NAME} is a veteran-owned mobile mechanic serving Jacksonville and surrounding areas 24 hours a day. Cars, trucks and motorcycles.', body, [org_schema(), crumbs_schema(trail)], 'about/')
def reviews():
    trail=[('Home',''),('Reviews','reviews/')]
    revs=''.join(f'<figure class="rv big" data-r><blockquote class="rq">“{E(r["text"])}”</blockquote><figcaption><strong>{E(r["name"])}</strong><span>{(stars(r["stars"],"stars sm")+" ") if r["stars"] else ""}{r["src"]} review · {r["age"]}</span></figcaption></figure>' for r in REVIEWS)
    body=f'''{phero(trail,'Reviews','What customers say', 'Straight from our Google and Yelp reviews, word for word.', photo=None, art=f'<a class="bigrate" href="{GBP}" target="_blank" rel="noopener">{ic("google")}<span class="br-n">{RATING}</span>{stars(RATING)}<span class="br-c">{RCOUNT} Google reviews</span><span class="br-l">Read them on Google {ic("arrow")}</span></a>')}
<section class="sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Quick answer</p><h2>How is {E(NAME)} rated?</h2><p class="sec-lead answer">{RATING} out of 5 stars from {RCOUNT} reviews on Google.</p></div><div class="rvs">{revs}</div><p class="center">{gbp_link(f'See all {RCOUNT} reviews on Google','btn line')}</p></div></section>{cta_band('Your turn. Call it in.')}'''
    return page('reviews/', f'Reviews | {NAME}', f'{NAME} is rated {RATING} out of 5 from {RCOUNT} Google reviews. Read what customers say about our mobile auto repair.', body, [org_schema(), crumbs_schema(trail)], 'reviews/')
GEN_FAQ=[
 ("Do you come to my location?", f"Yes. We're a mobile mechanic. We work at your home, your workplace or a roadside location in {AREA_LINE}."),
 ("What are your hours?", "We're open 24 hours a day, 7 days a week."),
 ("What services do you offer?", "Diagnostics, alternators, starters, batteries, brakes, water pumps, belts, tune-ups and routine maintenance."),
 ("What kinds of vehicles do you work on?", "Foreign and domestic cars, trucks, and motorcycles."),
 ("Are you veteran-owned?", "Yes. North Jax Mobile Mechanic is a veteran-owned business."),
 ("How do I get a repair started?", f"Call {PHONE} and tell us the year, make and model, what the vehicle is doing and where it's parked."),
 ("Where are you based?", "We're a service-area business on the north side of Jacksonville and serve Jacksonville and surrounding areas, including Callahan."),
]
def faq():
    trail=[('Home',''),('FAQ','faq/')]
    allf = GEN_FAQ + [x for s in SERVICES for x in s['faqs'] if not x[0].startswith('Brake out')]
    jump=''.join(f'<a href="#{s["slug"]}">{E(s["nav"])}</a>' for s in SERVICES)
    gen=''.join(f'<details class="qa" data-r><summary>{E(q)}{ic("chev")}</summary><p>{E(a)}</p></details>' for q,a in GEN_FAQ)
    per=''.join(f'<div class="faq-grp" id="{s["slug"]}"><h2>{ic(s["icon"])} {E(s["name"])}</h2>'+''.join(f'<details class="qa"><summary>{E(q)}{ic("chev")}</summary><p>{E(a)}</p></details>' for q,a in s['faqs'])+f'<a class="more" href="{R}services/{s["slug"]}/">{E(s["name"])} page {ic("arrow")}</a></div>' for s in SERVICES)
    body=f'''{phero(trail,'FAQ','Questions, answered', 'Hours, where we work, what we fix and how to get started.', photo='harley')}
<section class="sec"><div class="wrap faq-wrap"><aside class="faq-jump"><p>Jump to</p><a href="#general">General</a>{jump}</aside><div><div class="faq-grp" id="general"><h2>General</h2>{gen}</div>{per}</div></div></section>{cta_band()}'''
    return page('faq/', f'FAQ | {NAME}', 'Answers about our 24-hour mobile auto repair in Jacksonville: hours, service area, vehicles and every service we offer.', body, [faq_schema(allf), crumbs_schema(trail)], 'faq/')
def contact():
    trail=[('Home',''),('Contact','contact/')]
    sv=''.join(f'<option>{E(s["name"])}</option>' for s in SERVICES)
    body=f'''{phero(trail,'Contact','Call, text, and we roll out', f'Open 24 hours. Tell us what the vehicle is doing and where it is, and we come to you anywhere in {AREA_LINE}.', photo=None, art=dispatch('dispatch big'))}
<section class="sec"><div class="wrap two contact-grid"><div class="c-card" data-r><h2>Reach us</h2><p class="c-phone"><a href="{TEL}">{PHONE}</a></p><div class="ctas">{btn_call()}{btn_text()}</div>
<ul class="c-list"><li>{ic('clock')}<span><strong>Hours</strong> Open 24 hours, every day</span></li><li>{ic('pin')}<span><strong>Service area</strong> Jacksonville and surrounding areas. Mobile only: we come to your home, workplace or roadside location.</span></li><li>{ic('flag')}<span><strong>Veteran-owned</strong></span></li></ul>
<p class="foot-gbp">{gbp_link(f'Google profile · {RATING} ★ ({RCOUNT} reviews)','gbp pill')}</p></div>
<div class="c-card msg" data-r><h2>Write your text</h2><p class="small">Fill this in and tap the button. It opens a text message to {PHONE} on your phone, ready to send. Nothing is sent from this page.</p>
<form class="smsform" novalidate><label>Your name<input name="nm" autocomplete="name"></label><label>Year, make and model<input name="veh" placeholder="e.g. 2014 Ford F-150"></label><label>What do you need?<select name="sv"><option>Not sure, need a diagnosis</option>{sv}</select></label><label>Where is the vehicle?<input name="loc" placeholder="Home, work or roadside, and the area"></label><label>What's it doing?<textarea name="msg" rows="3"></textarea></label>
<div class="ctas"><button class="btn call" type="submit">{ic('sms')}<span>Open text message</span></button>{btn_call('btn ghost','Or call')}</div></form></div></div></section>
<section class="sec map-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">On the map</p><h2>Find us on Google Maps</h2><p class="sec-lead">We're mobile, so the pin marks our listing, not a shop you drive to.</p></div><div class="map" data-r><iframe title="{E(NAME)} on Google Maps" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p class="center">{gbp_link('Open our Google Business Profile','btn line')}</p></div></section>'''
    return page('contact/', f'Contact | 24/7 Mobile Mechanic {PHONE} | {NAME}', f'Call or text {PHONE}. Open 24 hours. Mobile auto repair at your home, work or roadside in Jacksonville and surrounding areas.', body, [org_schema(), crumbs_schema(trail)], 'contact/')
def notfound():
    body=f'''<section class="phero nf"><div class="wrap"><div class="nf-in">{car_svg('nf','carsvg nf-car')}<p class="kicker">404</p><h1>Wrong turn.</h1><p class="lead">That page isn't here. Let's get you back on the road.</p><div class="ctas"><a class="btn line" href="/nsjaxmobilemechanic-demo/">Back home</a>{btn_call()}</div></div></div></section>'''
    h = page('404.html', f'Page not found | {NAME}', 'Page not found.', body, [], '', 'nfp', pre='/nsjaxmobilemechanic-demo/')
    return h
