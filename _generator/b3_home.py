from b2_layout import *
def intro():
    return f'''<div class="intro" id="intro" aria-hidden="true"><div class="intro-in">{car_svg('intro','carsvg intro-car')}
<p class="intro-tag"><span>Brake out</span> <span>and strut</span> <span>your stuff</span></p></div><button class="intro-skip" tabindex="-1">Skip</button></div>'''
def dispatch(cls='dispatch'):
    return f'''<div class="{cls}" data-dispatch><div class="dp-top"><span class="dp-dot"></span><span>Open now · 24/7</span></div><p class="dp-time"><span data-hh>--</span><b>:</b><span data-mm>--</span> <small data-ap></small></p><p class="dp-sub">Jacksonville time · <span data-day></span></p><a class="dp-call" href="{TEL}">{ic('phone')} {PHONE}</a></div>'''
def symptoms_panel(uid='sym'):
    tabs = ''.join(f'<button role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-pin="{SV[s]["pin"][0]},{SV[s]["pin"][1]}"><span class="lamp"></span>{E(lbl)}</button>' for i,(k,lbl,s,t) in enumerate(SYMPTOMS))
    panels = ''.join(f'<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" {"" if i==0 else "hidden"}><p class="sp-k">{ic(SV[s]["icon"])} Sounds like: <strong>{E(SV[s]["name"])}</strong></p><p>{E(t)}</p><div class="sp-cta"><a class="btn line" href="{R}services/{s}/">{E(SV[s]["nav"].capitalize())} {ic("arrow")}</a>{btn_call("btn call sm","Call it in")}</div></div>' for i,(k,lbl,s,t) in enumerate(SYMPTOMS))
    pin0 = '<line class="croad" x1="-40" y1="76.6" x2="280" y2="76.6"/>'
    pin = pin0 + '<g class="cpin" transform="translate(150 34)"><circle r="9" class="cp-ring"/><circle r="3.6" class="cp-dot"/></g>'
    return f'''<div class="sym" data-sym><div class="sym-stage"><div class="sym-road" aria-hidden="true"></div>{car_svg(uid,'carsvg sym-car',pin)}<p class="sym-note">Illustration, not your car. Pick a symptom to see where we'd start.</p></div>
<div class="sym-ui"><div class="sym-tabs" role="tablist" aria-label="What is your vehicle doing?">{tabs}</div><div class="sym-panels">{panels}</div></div></div>'''
def home():
    mq = ''.join(f'<span>{E(x.title() if x!="tune-ups" else "Tune-Ups")}</span><i>✦</i>' for x in LISTED)
    places = ''.join(f'<article class="place" data-r>{ic(k)}<h3>{t}</h3><p>{d}</p></article>' for k,t,d in PLACES)
    veh_ph = {'car':'jaguar','truck':'engine-timing','moto':'gsxr-day'}
    veh = ''.join(f'<article class="veh tilt" data-r><div class="veh-ph">{img(veh_ph[k], "", "(max-width: 800px) 100vw, 33vw")}</div><div class="veh-tx">{ic(k)}<h3>{t}</h3><p>{d}</p></div></article>' for k,t,d in VEHICLES)
    svc = ''.join(f'<a class="svc-card tilt" href="{R}services/{s["slug"]}/" data-r><span class="svc-ic">{ic(s["icon"])}</span><h3>{E(s["name"])}</h3><p>{E(s["lead"].split(". ")[1] if ". " in s["lead"] else s["lead"])}</p><span class="more">Learn more {ic("arrow")}</span></a>' for s in SERVICES)
    revs = ''.join(f'<figure class="rv" data-r><blockquote class="rq">“{E(r["text"])}”</blockquote><figcaption><strong>{E(r["name"])}</strong><span>{(stars(r["stars"],"stars sm")+" ") if r["stars"] else ""}{r["src"]} review</span></figcaption></figure>' for r in REVIEWS)
    body = f'''{intro()}
<section class="hero"><div class="hero-bg" aria-hidden="true">{img('corvette-bay','hero-img','100vw',eager=True,alt='')}</div><div class="hero-shade" aria-hidden="true"></div><div class="streaks" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<div class="wrap hero-grid"><div class="hero-copy"><p class="kicker"><span class="vetchip">{ic('flag')} Veteran-owned</span> Mobile auto repair · Jacksonville, FL</p>
<h1 class="split">The mechanic that comes to <em>you</em>, day or night.</h1>
<p class="lead">Foreign and domestic cars, trucks and motorcycles, fixed at your home, your workplace or the roadside. Diagnostics, alternators, starters, batteries, brakes, water pumps, belts, tune-ups and routine maintenance.</p>
<div class="ctas">{btn_call('btn call xl')}{btn_text('btn ghost xl','Text us')}</div>
<a class="trust" href="{GBP}" target="_blank" rel="noopener">{stars(RATING)}<span><strong>{RATING}</strong> on Google · {RCOUNT} reviews</span></a></div>
<div class="hero-side">{dispatch()}</div></div>
<a class="scrollcue" href="#symptoms" aria-label="Scroll to the symptom checker"><span></span></a></section>
<div class="marquee" aria-label="Services we offer"><div class="mq-track">{mq}{mq}</div></div>
<section class="sec sym-sec" id="symptoms"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Tap the brakes</p><h2>What's your car doing?</h2><p class="sec-lead">Pick the symptom that sounds closest. We'll point you to the service, then you can call it in.</p></div>{symptoms_panel()}</div></section>
<section class="sec places-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Mobile means mobile</p><h2>Where do we fix it? Wherever it's sitting.</h2><p class="sec-lead">We bring the repair to you anywhere in {AREA_LINE}, any hour of the day.</p></div><div class="places">{places}</div></div></section>
<section class="sec svc-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">Services</p><h2>Everything on our list, done on-site</h2></div><div class="svc-grid">{svc}</div><p class="center" data-r><a class="btn line" href="{R}services/">All services {ic('arrow')}</a></p></div></section>
<section class="sec veh-sec"><div class="wrap"><div class="sec-head" data-r><p class="kicker">What we work on</p><h2>Cars, trucks and motorcycles</h2><p class="sec-lead">Foreign and domestic. If it rolls into your driveway, we can roll up beside it.</p></div><div class="vehs">{veh}</div></div></section>
<section class="sec promise"><div class="wrap promise-grid"><div class="promise-ph" data-r>{img('corvette-brakes','', '(max-width: 900px) 100vw, 45vw')}<span class="ph-glow" aria-hidden="true"></span></div><div class="promise-tx" data-r><p class="kicker">Our word</p><h2>Honest pricing. Quality work. Back on the road.</h2><blockquote class="owner">“{PROMISE}”</blockquote>
<ul class="ticks"><li>{ic('check')} Veteran-owned and operated</li><li>{ic('check')} Open 24 hours, 7 days a week</li><li>{ic('check')} Home, workplace or roadside</li><li>{ic('check')} Foreign and domestic</li></ul><a class="btn line" href="{R}about/">About us {ic('arrow')}</a></div></div></section>
<section class="sec gauges"><div class="wrap"><div class="odos">
<div class="odo" data-r><p class="odo-n" data-count="24">24</p><p class="odo-l">Hours a day</p></div>
<div class="odo" data-r><p class="odo-n" data-count="7">7</p><p class="odo-l">Days a week</p></div>
<div class="odo" data-r><p class="odo-n" data-count="4.1" data-dec="1">4.1</p><p class="odo-l">Google rating</p></div>
<div class="odo" data-r><p class="odo-n" data-count="3">3</p><p class="odo-l">Places we work: home, work, roadside</p></div></div></div></section>
<section class="sec rv-sec"><div class="wrap"><div class="sec-head row" data-r><div><p class="kicker">Reviews</p><h2>What customers say</h2></div><a class="rv-sum" href="{GBP}" target="_blank" rel="noopener">{ic('google')}<span class="rv-n">{RATING}</span>{stars(RATING)}<span>{RCOUNT} Google reviews</span></a></div><div class="rvs">{revs}</div><p class="center" data-r><a class="btn line" href="{R}reviews/">More about our reviews {ic('arrow')}</a> {gbp_link('Read them all on Google','btn line')}</p></div></section>
<section class="sec teasers"><div class="wrap teaser-grid">
<a class="teaser" href="{R}work/" data-r>{img('mustang','', '(max-width: 900px) 100vw, 33vw')}<span class="t-tx"><small>Gallery</small><strong>Our work</strong></span></a>
<a class="teaser" href="{R}about/" data-r>{img('shop-dog','', '(max-width: 900px) 100vw, 33vw')}<span class="t-tx"><small>Veteran-owned</small><strong>About us</strong></span></a>
<a class="teaser" href="{R}faq/" data-r>{img('harley','', '(max-width: 900px) 100vw, 33vw')}<span class="t-tx"><small>Answers</small><strong>FAQ</strong></span></a></div></section>
{cta_band()}'''
    faqs = [("Do you come to me?", f"Yes. {NAME} is fully mobile. We work at your home, your workplace or a roadside location in {AREA_LINE}."),
            ("What are your hours?", "We're open 24 hours a day, 7 days a week."),
            ("What vehicles do you work on?", "Foreign and domestic cars, trucks, and motorcycles."),
            ("Is North Jax Mobile Mechanic veteran-owned?", "Yes. We're a veteran-owned business.")]
    title = f"{NAME} | 24/7 Mobile Auto Repair in Jacksonville, FL"
    desc = f"Veteran-owned mobile mechanic open 24 hours in Jacksonville and surrounding areas. Diagnostics, alternators, starters, batteries, brakes, water pumps, belts, tune-ups. Call {PHONE}."
    return page('', title, desc, body, [org_schema(), {"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}], '', 'home')
