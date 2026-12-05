import json, html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *
from data_svc import SERVICES, SV, SYMPTOMS
E = html.escape
R = '@@/'
ICON = {
 'phone':'<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/>',
 'sms':'<path d="M4 4h16v12H8l-4 4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M8 9h8M8 12h5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'pin':'<path d="M12 22s7-7.1 7-12.5A7 7 0 0 0 5 9.5C5 14.9 12 22 12 22z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9.5" r="2.5" fill="currentColor"/>',
 'clock':'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'check':'<path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
 'arrow':'<path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
 'chev':'<path d="m6 9 6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
 'star':'<path d="m12 2.8 2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3L2.9 9.5l6.3-.9z" fill="currentColor"/>',
 'flag':'<path d="M5 21V4m0 0h11l-2 4 2 4H5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 'diag':'<rect x="3" y="5" width="18" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M6 11h3l1.5-3 3 6 1.5-3h3M9 21h6M12 17v4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
 'bolt':'<path d="M13 2 4 14h7l-1 8 9-12h-7z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 'batt':'<rect x="3" y="7" width="18" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M7 4v3M17 4v3M6.5 13.5h4M15 11.5v4M13 13.5h4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'brake':'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5.6 6.5A9 9 0 0 1 12 3v4.5a4.5 4.5 0 0 0-3.4 1.5z" fill="currentColor"/>',
 'temp':'<path d="M12 3a2 2 0 0 0-2 2v9.3a4 4 0 1 0 4 0V5a2 2 0 0 0-2-2z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 9v7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M17 7h3M17 11h3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'wrench':'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.1L3 17.7 6.3 21l6.3-6.3a4 4 0 0 0 5.1-5.4l-2.6 2.6-2.4-.6-.6-2.4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 'home':'<path d="M3 11 12 4l9 7v9H3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M10 20v-5h4v5" fill="none" stroke="currentColor" stroke-width="2"/>',
 'work':'<rect x="3" y="7" width="18" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M9 7V4h6v3M3 12h18" fill="none" stroke="currentColor" stroke-width="2"/>',
 'road':'<path d="M8 21 10 3M16 21 14 3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 5v2m0 4v2m0 4v2" stroke="currentColor" stroke-width="2"/>',
 'car':'<path d="M3 15v-3l2-5h14l2 5v3a1 1 0 0 1-1 1h-1a2 2 0 0 1-4 0H9a2 2 0 0 1-4 0H4a1 1 0 0 1-1-1zM5 12h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 'truck':'<path d="M2 6h11v10H2zM13 9h5l3 4v3h-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="6" cy="17.5" r="2" fill="currentColor"/><circle cx="17" cy="17.5" r="2" fill="currentColor"/>',
 'moto':'<circle cx="5.5" cy="16" r="3.5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="18.5" cy="16" r="3.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5.5 16 9 10h5l4.5 6M14 10l-2-4h3" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 'shield':'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="m8.5 12 2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
 'google':'<path d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3z" fill="#4285F4"/><path d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22z" fill="#34A853"/><path d="M6.4 14c-.2-.6-.3-1.3-.3-2s.1-1.4.3-2V7.4H3.1a10 10 0 0 0 0 9.2z" fill="#FBBC05"/><path d="M12 5.9c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.4L6.4 10C7.2 7.7 9.4 5.9 12 5.9z" fill="#EA4335"/>',
}
def ic(n, cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg>'
def img(key, cls='', sizes='(max-width: 800px) 100vw, 50vw', eager=False, alt=None):
    a, w, h = PH[key]; a = alt or a
    big = w > 800
    srcset = f'{R}assets/img/{key}-800.webp 800w, {R}assets/img/{key}-1600.webp {min(w,1600)}w' if big else f'{R}assets/img/{key}-800.webp {w}w'
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{R}assets/img/{key}-{1600 if (eager and big) else 800}.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(a)}" {load}>'
def stars(r, cls='stars'):
    pct = r/5*100
    row = ''.join(ic('star','st') for _ in range(5))
    return f'<span class="{cls}" role="img" aria-label="{r} out of 5 stars"><span class="st-base">{row}</span><span class="st-fill" style="width:{pct:.0f}%">{row}</span></span>'
def btn_call(cls='btn call', label=None):
    return f'<a class="{cls}" href="{TEL}" data-mag>{ic("phone")}<span>{label or "Call " + PHONE}</span></a>'
def btn_text(cls='btn ghost', label='Text us'):
    return f'<a class="{cls}" href="sms:{SMSN}" data-sms>{ic("sms")}<span>{label}</span></a>'
def gbp_link(label=None, cls='gbp'):
    return f'<a class="{cls}" href="{GBP}" target="_blank" rel="noopener">{ic("google")}<span>{label or "See us on Google"}</span></a>'
# --- the logo car (inline SVG reused in the intro, hero stage and symptom panel)
import logo as LG
def car_svg(uid, cls='carsvg', extra=''):
    return f'<svg class="{cls}" viewBox="0 8 240 70" aria-hidden="true">{LG.CAR_DARK(uid)}{extra}</svg>'
def logo_img(variant='lockup-notag-dark', cls='logo', w=None):
    return f'<img class="{cls}" src="{R}assets/brand/nsjax-{variant}.svg" alt="{E(NAME)} logo" width="{w or 220}" height="60">'
