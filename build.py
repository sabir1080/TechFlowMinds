#!/usr/bin/env python3
"""Build the TechFlow Minds static site into ./public.

All page content (English + Urdu) lives in content.py. Run:  python3 build.py
"""
import html
import json
import re
import shutil
from urllib.parse import quote
from pathlib import Path

import content as C

ROOT = Path(__file__).parent
OUT = ROOT / "public"
SITE = "TechFlow Minds"
SITE_URL = "https://techflowminds.com"

ICONS = {
    "trade": '<path d="M3 7h13l-3-3M21 17H8l3 3"/>',
    "rest": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 21V3c-2.5 1-4 4-4 8h4"/>',
    "edu": '<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2.5 9 2.5 12 0v-5"/>',
    "med": '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    "pharm": '<path d="M10.5 20.5a5 5 0 0 1-7-7l6-6a5 5 0 0 1 7 7z"/><path d="M8.5 8.5l7 7"/>',
    "custom": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    "idea": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>',
    "design": '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 9h18M8 9v9"/>',
    "rocket": '<path d="M5 15c-1 1-2 4-2 6 2 0 5-1 6-2M9 15l-3-3c1-4 5-9 12-9 0 7-5 11-9 12z"/><circle cx="14.5" cy="9.5" r="1.5"/>',
}


def svg_icon(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


class Page:
    """Collects Urdu strings for one page while its HTML is generated."""

    def __init__(self):
        self.ur = dict(C.COMMON_UR)

    def t(self, key, en, ur, tag="span", cls="", attrs=""):
        self.ur[key] = ur
        c = f' class="{cls}"' if cls else ""
        return f'<{tag}{c}{attrs} data-i18n="{key}">{html.escape(en)}</{tag}>'

    def s(self, key, pair, **kw):
        """Shortcut for an (en, ur) tuple."""
        return self.t(key, pair[0], pair[1], **kw)


def cell(pg, key, v):
    if isinstance(v, tuple):
        return pg.s(key, v)
    return html.escape(v)


def header(r, cta=""):
    links = [
        (f"{r}index.html#products", "nav.products", "Products"),
        (f"{r}index.html#games", "nav.games", "Games"),
        (f"{r}products/custom-software.html", "nav.custom", "Custom Software"),
        (f"{r}index.html#why", "nav.why", "Why us"),
        (f"{r}index.html#contact", "nav.contact", "Contact"),
    ]
    lis = "\n".join(f'      <li><a href="{h}" data-i18n="{k}">{t}</a></li>' for h, k, t in links)
    return f'''<header class="nav">
  <div class="wrap">
    <a class="brand" href="{r}index.html" aria-label="{SITE}">
      <img src="{r}assets/img/logo-mark.svg" width="36" height="38" alt="">
      <span class="latin">TechFlow <b>Minds</b></span>
    </a>
    <ul>
{lis}
    </ul>
    <div class="nav-actions">
      <div class="lang" role="group" aria-label="Language">
        <button type="button" id="lang-en" data-l="en" aria-pressed="true">English</button>
        <button type="button" id="lang-ur" data-l="ur" aria-pressed="false">اردو</button>
      </div>
      {cta or '<a class="btn btn-primary" href="#contact" data-i18n="nav.demo">Book a demo</a>'}
    </div>
  </div>
</header>'''


WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>')


SOCIAL_ICONS = {
    "facebook": '<path fill="currentColor" d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.2c-1.2 0-1.6.8-1.6 1.6V12h2.7l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/>',
    "youtube": '<path fill="currentColor" d="M22.5 7.2a2.8 2.8 0 0 0-2-2C18.8 4.7 12 4.7 12 4.7s-6.8 0-8.5.5a2.8 2.8 0 0 0-2 2A29 29 0 0 0 1 12a29 29 0 0 0 .5 4.8 2.8 2.8 0 0 0 2 2c1.7.5 8.5.5 8.5.5s6.8 0 8.5-.5a2.8 2.8 0 0 0 2-2A29 29 0 0 0 23 12a29 29 0 0 0-.5-4.8zM9.8 15.2V8.8l5.7 3.2z"/>',
}


def social_links():
    links = "".join(
        f'<a href="{url}" target="_blank" rel="noopener" aria-label="TechFlow Minds on {name}" title="{name}">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true">{SOCIAL_ICONS[key]}</svg></a>'
        for key, name, url in C.SOCIAL
    )
    return f'<div class="foot-social">{links}</div>'


def org_json():
    """Structured data that ties the website to its official social pages."""
    return json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": SITE, "url": SITE_URL + "/",
        "logo": SITE_URL + "/assets/img/icon-512.png", "email": C.CONTACT["email"],
        "telephone": C.CONTACT["whatsapp"], "sameAs": [url for _, _, url in C.SOCIAL],
    }, ensure_ascii=False)


def footer(r):
    return f'''<footer>
  <div class="wrap">
    <a class="brand" href="{r}index.html"><img src="{r}assets/img/logo-mark.svg" width="30" height="32" alt=""><span class="latin">TechFlow <b>Minds</b></span></a>
    <nav><a href="{r}index.html#products" data-i18n="nav.products">Products</a><a href="{r}index.html#games" data-i18n="nav.games">Games</a><a href="{r}products/custom-software.html" data-i18n="nav.custom">Custom Software</a><a href="{r}index.html#contact" data-i18n="nav.contact">Contact</a></nav>
    <div class="foot-contact">
      <a {mail_attrs()} class="latin">{C.CONTACT["email"]}</a>
      <a {wa_attrs()} target="_blank" rel="noopener"><span data-i18n="c.wa">WhatsApp</span> <span class="latin">{C.CONTACT["whatsapp"]}</span></a>
      <a href="{tel_url()}"><span data-i18n="c.call">Call</span> <span class="latin">{C.CONTACT["whatsapp"]}</span></a>
    </div>
    {social_links()}
    <span data-i18n="foot">© 2026 TechFlow Minds. All rights reserved.</span>
  </div>
</footer>'''


def layout(r, title, desc, body, ur, page_class="", nav_cta=""):
    return f'''<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TechFlow Minds">
<meta property="og:image" content="https://techflowminds.com/assets/img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://techflowminds.com/assets/img/og-image.png">
<meta name="theme-color" content="#071A1E">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="{r}assets/img/favicon-64.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Manrope:wght@400;500;600;700&family=JetBrains+Mono:wght@500&family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{r}assets/css/style.css">
<script type="application/ld+json">{org_json()}</script>
</head>
<body class="{page_class}">
{header(r, nav_cta)}
<main id="top">
{body}
</main>
{footer(r)}
<a class="wa-float" {wa_attrs()} target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_ICON}<span data-i18n="c.chat">Chat on WhatsApp</span></a>
<script type="application/json" id="i18n-ur">{json.dumps(ur, ensure_ascii=False)}</script>
<script src="{r}assets/js/main.js"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "6cb3620420ee449593db2e0eac2b183d"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''


TOPIC = "TechFlow Minds products"  # set per page in main(); used in pre-filled messages


def _topic(lang, topic):
    t = topic or TOPIC
    if lang == "ro" and t == "TechFlow Minds products":
        return "TechFlow Minds ki products"
    return t


def wa_text(lang="en", topic=None, line=None):
    """Editable WhatsApp message: English, or Roman Urdu ("ro") for the Urdu page."""
    t = _topic(lang, topic)
    if lang == "ro":
        return ("Assalam-o-Alaikum TechFlow Minds,\n"
                + (line[1] if line else f"Main ne aap ki website dekhi hai aur mujhe {t} mein dilchaspi hai.") + "\n"
                "Naam: \nShehar: \nBarah-e-karam details bhej dein.")
    return ("Assalam-o-Alaikum TechFlow Minds,\n"
            + (line[0] if line else f"I saw your website and I am interested in {t}.") + "\n"
            "Name: \nCity: \nPlease share the details.")


def wa_url(topic=None, lang="en", line=None):
    return f"{C.CONTACT['wa_link']}?text={quote(wa_text(lang, topic, line))}"


def mail_parts(topic=None, lang="en"):
    t = _topic(lang, topic)
    if lang == "ro":
        subject = f"Maloomat: {t}"
        body = (f"Assalam-o-Alaikum TechFlow Minds,\n\n"
                f"Main ne aap ki website dekhi hai aur mujhe {t} mein dilchaspi hai.\n\n"
                f"Naam:\nCompany:\nShehar:\nPhone:\n\nBarah-e-karam details bhej dein.\n")
    else:
        subject = f"Enquiry: {t}"
        body = (f"Assalam-o-Alaikum TechFlow Minds,\n\n"
                f"I saw your website and I am interested in {t}.\n\n"
                f"Name:\nCompany:\nCity:\nPhone:\n\nPlease share the details.\n")
    return subject, body


def mail_url(topic=None, lang="en"):
    subject, body = mail_parts(topic, lang)
    return f"mailto:{C.CONTACT['email']}?subject={quote(subject)}&body={quote(body)}"


def gmail_url(topic=None, lang="en"):
    """Gmail's web compose window: used on computers, where mailto often has no mail app to open."""
    subject, body = mail_parts(topic, lang)
    return (f"https://mail.google.com/mail/?view=cm&fs=1&to={quote(C.CONTACT['email'])}"
            f"&su={quote(subject)}&body={quote(body)}")


def wa_attrs(topic=None, line=None):
    """href in English plus the Roman Urdu version the language toggle swaps in."""
    return f'href="{wa_url(topic, "en", line)}" data-href-ur="{wa_url(topic, "ro", line)}"'


def mail_attrs(topic=None):
    return (f'href="{mail_url(topic)}" data-href-ur="{mail_url(topic, "ro")}" '
            f'data-gmail="{gmail_url(topic)}" data-gmail-ur="{gmail_url(topic, "ro")}"')


def tel_url():
    return "tel:+" + re.sub(r"\D", "", C.CONTACT["whatsapp"])


def reach(pg):
    c = C.CONTACT
    return f'''<div class="reach">
        <a {mail_attrs()}>{pg.s("c.email", ("Email", "ای میل"), tag="small")}<span class="latin">{c["email"]}</span></a>
        <a {wa_attrs()} target="_blank" rel="noopener">{pg.s("c.wa", ("WhatsApp", "واٹس ایپ"), tag="small")}<span class="latin">{c["whatsapp"]}</span></a>
        <a href="{tel_url()}">{pg.s("c.call", ("Call", "کال کریں"), tag="small")}<span class="latin">{c["whatsapp"]}</span></a>
      </div>
      <button type="button" class="copy-email" data-copy="{c["email"]}"><span data-i18n="c.copy">Copy email address</span></button>'''


def contact_block(pg, preset, trial=0):
    opts = "".join(
        f'<option{" selected" if n == preset else ""}>{html.escape(n)}</option>' for n in C.ALL_PRODUCT_NAMES
    )
    after = list(C.CONTACT_AFTER)
    sub = ("Tell us which product you need and we will set up a free demo.", "بتائیں کون سی پروڈکٹ چاہیے، ہم مفت ڈیمو کا انتظام کریں گے۔")
    if trial:
        after[1] = (f"We set up your {trial}-day free trial and show you how it works.", f"ہم آپ کا {trial} دن کا مفت ٹرائل شروع کر کے استعمال کا طریقہ دکھائیں گے۔")
        sub = (f"Send us your number and we will start your {trial}-day free trial.", f"اپنا نمبر بھیجیں، ہم آپ کا {trial} دن کا مفت ٹرائل شروع کر دیں گے۔")
    steps = "".join(f'<li><b>{i}</b>{pg.s(f"c.a{i}", after[i-1])}</li>' for i in (1, 2, 3))
    return f'''<section id="contact">
  <div class="wrap contact-grid">
    <div class="sec-head" style="margin:0">
      {pg.s("c.eyebrow", ("Contact", "رابطہ"), cls="eyebrow")}
      {pg.s("c.title", ("See it working with your own data.", "اپنے ڈیٹا کے ساتھ چلتا ہوا دیکھیں۔"), tag="h2")}
      {pg.s("c.sub", sub, tag="p")}
      <ul class="after">{steps}</ul>
      {reach(pg)}
    </div>
    {form_block(pg, opts)}
  </div>
</section>'''


def form_block(pg, opts, extra=""):
    return f'''<form class="js-form" novalidate>
      <div class="f2">
        <label for="f-name">{pg.s("f.name", ("Name", "نام"))}<input id="f-name" required autocomplete="name"></label>
        <label for="f-phone">{pg.s("f.phone", ("Phone or WhatsApp", "فون یا واٹس ایپ"))}<input id="f-phone" required inputmode="tel" autocomplete="tel" placeholder="03xx xxxxxxx"></label>
      </div>
      <label for="f-product">{pg.s("f.product", ("Product", "پروڈکٹ"))}<select id="f-product">{opts}</select></label>
      {extra}
      <label for="f-msg">{pg.s("f.msg", ("Message", "پیغام"))}<textarea id="f-msg"></textarea></label>
      <p class="form-error" hidden data-i18n="f.err">Please enter your name and phone number.</p>
      <button class="btn btn-primary" type="submit" data-i18n="f.send">Send on WhatsApp</button>
      <p class="note" hidden data-i18n="f.note">WhatsApp opened with your message. Press send there and we will reply soon.</p>
    </form>'''


def others_block(pg, current):
    cards = []
    for p in C.PRODUCTS:
        if p["slug"] == current:
            continue
        cards.append(f'''<a class="oc pa-{p["key"]}" href="{p["slug"]}.html"><span class="ico i-{p["key"]}">{svg_icon(p["key"])}</span><span><span class="nm latin">{p["name"]}</span><small>{pg.s(f"tag.{p['key']}", p["tag"])}</small></span></a>''')
    if current != "custom-software":
        cards.append(f'''<a class="oc" href="custom-software.html"><span class="ico i-trade">{svg_icon("custom")}</span><span><span class="nm" data-i18n="nav.custom">Custom Software</span><small>{pg.s("tag.custom", C.CUSTOM["tag"])}</small></span></a>''')
    return f'''<section>
  <div class="wrap">
    <div class="sec-head">{pg.s("o.title", ("Other TechFlow products", "ٹیک فلو کی دیگر پروڈکٹس"), tag="h2")}</div>
    <div class="others">{"".join(cards)}</div>
  </div>
</section>'''


def spark(points):
    w, h = 300, 54
    mx, mn = max(points), min(points)
    xs = [i * w / (len(points) - 1) for i in range(len(points))]
    ys = [h - 6 - (v - mn) / (mx - mn or 1) * (h - 12) for v in points]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    return (f'<svg class="spark" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
            f'<polygon points="0,{h} {line} {w},{h}" fill="var(--pa-hero)" opacity=".14"/>'
            f'<polyline points="{line}" fill="none" stroke="var(--pa-hero)" stroke-width="2" vector-effect="non-scaling-stroke"/>'
            f'<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="3.5" fill="var(--pa-hero)"/></svg>')


def screen(pg, p):
    nav = "".join(pg.s(f"m{i}.t", m[0]) for i, m in enumerate(p["modules"][:5], 1))
    kpis = "".join(f'<div class="kpi">{pg.s(f"k{i}", k[0], tag="small")}<b>{html.escape(k[1])}</b></div>'
                   for i, k in enumerate(p["kpis"], 1))
    th = "".join(pg.s(f"col{i}", c, tag="th") for i, c in enumerate(p["cols"], 1))
    rows = []
    for ri, row in enumerate(p["rows"], 1):
        *cells, status = row
        tds = "".join(f"<td>{cell(pg, f'r{ri}c{ci}', v)}</td>" for ci, v in enumerate(cells, 1))
        kind, en, ur = status
        tds += f'<td>{pg.t(f"st.{kind}.{en}", en, ur, cls=f"st {kind}")}</td>'
        rows.append(f"<tr>{tds}</tr>")
    return f'''<div class="screen" aria-label="{p["name"]} preview">
      <div class="screen-bar"><span class="dots"><i></i><i></i><i></i></span><span class="latin">{p["name"]}</span> · {pg.s("dash", ("Dashboard", "ڈیش بورڈ"))}{pg.s("sample", ("Sample data", "نمونہ ڈیٹا"), cls="sample")}</div>
      <div class="screen-body">
        <div class="screen-nav">{nav}</div>
        <div class="screen-main">
          <div class="kpis">{kpis}</div>
          {spark(p["spark"])}
          <div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
        </div>
      </div>
    </div>'''


def modules(pg, items, key_prefix, eyebrow, title, sub):
    cards = "".join(
        f'<article class="mod">{pg.s(f"{key_prefix}{i}.t", m[0], tag="h3")}{pg.s(f"{key_prefix}{i}.d", m[1], tag="p")}</article>'
        for i, m in enumerate(items, 1))
    return f'''<section id="modules">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("mods.eyebrow", eyebrow, cls="eyebrow")}
      {pg.s("mods.title", title, tag="h2")}
      {pg.s("mods.sub", sub, tag="p")}
    </div>
    <div class="mods">{cards}</div>
  </div>
</section>'''


def pricing_block(pg, p):
    pr = p.get("pricing")
    if not pr:
        return ""
    cards = []
    for i, pl in enumerate(pr["plans"], 1):
        k = f"pr{i}"
        items = "".join(f'<li>{pg.s(f"{k}.i{j}", it)}</li>' for j, it in enumerate(pl["items"], 1))
        ask = (f"I am interested in the {p['name']} {pl['name'][0]} package (Rs {pl['price']}/month).",
               f"Mujhe {p['name']} ka {pl['name'][0]} package (Rs {pl['price']}/month) chahiye.")
        yearly = (f'<p class="price-yr"><span class="latin">Rs {pl["yearly"]}</span> '
                  f'{pg.s("pr.yr", ("per year (2 months free)", "سالانہ (2 ماہ مفت)"))}</p>') if pl.get("yearly") else ""
        badge = pg.s("pr.popular", ("Most popular", "سب سے مقبول"), cls="price-badge") if pl.get("popular") else ""
        cards.append(f'''<article class="price{' popular' if pl.get('popular') else ''}">
      {badge}{pg.s(f"{k}.n", pl["name"], tag="h3")}
      {pg.s(f"{k}.f", pl["for"], tag="p", cls="price-for")}
      <div class="price-amt"><span class="latin">Rs {pl["price"]}</span>{pg.s("pr.mo", ("/month", "/ماہانہ"), tag="small")}</div>
      {yearly}
      <ul>{items}</ul>
      <a class="btn {'btn-primary' if pl.get('popular') else 'price-out'}" {wa_attrs(line=ask)} target="_blank" rel="noopener">{pg.s("pr.cta", ("Get this package", "یہ پیکج لیں"))}</a>
    </article>''')
    return f'''<section id="pricing" class="band-soft">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("pr.eyebrow", ("Pricing", "قیمتیں"), cls="eyebrow")}
      {pg.s("pr.title", pr["title"], tag="h2")}
      {pg.s("pr.sub", pr["sub"], tag="p")}
    </div>
    <div class="prices">{"".join(cards)}</div>
  </div>
</section>'''


def who_block(pg, items, title):
    chips = "".join(pg.s(f"who{i}", w) for i, w in enumerate(items, 1))
    return f'''<section class="band-soft">
  <div class="wrap split">
    <div class="sec-head" style="margin:0">
      {pg.s("who.eyebrow", ("Built for", "کن کے لیے"), cls="eyebrow")}
      {pg.s("who.title", title, tag="h2")}
    </div>
    <div class="who">{chips}</div>
  </div>
</section>'''


def demo_line(pg, p):
    if p.get("trial"):  # a free trial started on WhatsApp instead of an open demo
        n = p["trial"]
        ask = (f"I would like to start the {n}-day free trial of {p['name']}.", f"Mujhe {p['name']} ka {n} din ka free trial shuru karna hai.")
        return (f'<div class="demo-line"><a {wa_attrs(line=ask)} target="_blank" rel="noopener">'
                f'{pg.s("trial.wa", ("Start your free trial on WhatsApp", "واٹس ایپ پر مفت ٹرائل شروع کریں"))} <span class="arrow">↗</span></a>'
                f'{pg.s("trial.note", (f"Use the full software free for {n} days. We help you set it up.", f"{n} دن مکمل سافٹ ویئر مفت استعمال کریں۔ سیٹ اپ میں ہم مدد کریں گے۔"), tag="small")}</div>')
    d = p.get("demo")
    if not d:
        return ""
    demo_ask = (f"I would like a demo login for {p['name']}.", f"Mujhe {p['name']} ka demo login chahiye.")
    return (f'<div class="demo-line"><a href="{d["url"]}" target="_blank" rel="noopener">'
            f'<span data-i18n="demo.btn">Open the live demo</span> <span class="arrow">↗</span></a>'
            + (f'<a class="demo-wa" {wa_attrs(line=demo_ask)} target="_blank" rel="noopener">'
               f'{pg.s("demo.login", d["login"], tag="small")}</a>' if d.get("login_on_whatsapp")
               else pg.s("demo.login", d["login"], tag="small")) +
            f'<small data-i18n="demo.note">Runs on a free server: the first visit can take about a minute.</small></div>')


def hero_visual(pg, p):
    shots = p.get("shots")
    if not shots:
        return screen(pg, p)
    f, cap = shots[0]
    src = f"../assets/screens/{p['slug']}/{f}"
    cls = "phone" if p["shots_kind"] == "phone" else "shot-hero"
    return f'<figure class="{cls}"><img src="{src}" alt="{html.escape(p["name"] + " " + cap[0])}" loading="eager"></figure>'


PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
PIC = svg_icon("design")


def player(p, v, r):
    """One video. A YouTube video with a poster loads its player only when clicked (see main.js)."""
    if v.get("youtube"):
        name = html.escape(p["name"])
        if not v.get("poster"):
            return (f'<iframe src="https://www.youtube-nocookie.com/embed/{v["youtube"]}" title="{name} video" '
                    'loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>')
        return (f'<a class="yt" href="https://www.youtube.com/watch?v={v["youtube"]}" data-yt="{v["youtube"]}" '
                f'target="_blank" rel="noopener" aria-label="Play {name} video"><img src="{r}{v["poster"]}" alt="" loading="lazy">'
                f'<span class="yt-play">{PLAY}</span></a>')
    poster = f' poster="{r}{v["poster"]}"' if v.get("poster") else ""
    preload = "none" if poster else "metadata"
    return f'<video controls preload="{preload}" playsinline{poster}><source src="{r}{v["file"]}" type="video/mp4"></video>'


def video_block(pg, p, r="../"):
    v = p.get("video")
    if v and (v.get("file") or v.get("youtube")):
        media = player(p, v, r)
    else:
        media = (f'<div class="ph ph-video"><span class="ph-icon">{PLAY}</span>'
                 f'{pg.s("ph.video", ("Video coming soon", "ویڈیو جلد آ رہی ہے"), tag="b")}'
                 f'{pg.s("ph.video.sub", ("A walkthrough of the product will appear here.", "یہاں پروڈکٹ کی تفصیلی ویڈیو دکھائی جائے گی۔"), tag="small")}</div>')
    portrait = " video-portrait" if v and v.get("portrait") else ""
    frames = f'<div class="video-frame{portrait}">{media}</div>'
    ad = p.get("ad")  # a second, short upright video shown next to the main one
    if ad:
        frames = f'''<div class="video-pair">
      <figure><div class="video-frame video-portrait">{player(p, ad, r)}</div>{pg.s("v.ad", ad["label"], tag="figcaption")}</figure>
      <figure>{frames}{pg.s("v.main", v["label"], tag="figcaption")}</figure>
    </div>'''
    top = p.get("presenter")  # shown large above the others; "tall" for an upright 9:16 video
    if top:
        tall = " video-tall" if top.get("tall") else ""
        frames = f'''<figure class="video-top"><div class="video-frame{tall}">{player(p, top, r)}</div>{pg.s("v.top", top["label"], tag="figcaption")}</figure>
    {frames}'''
    return f'''<section id="video">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("v.eyebrow", ("Video", "ویڈیو"), cls="eyebrow")}
      {pg.s("v.title", ("See it in action.", "اسے چلتا ہوا دیکھیں۔"), tag="h2")}
    </div>
    {frames}
  </div>
</section>'''


def gallery(pg, p):
    shots = p.get("shots")
    if shots is None:
        return ""
    if not shots:
        n = 6 if p.get("shots_kind") == "desktop" else 5
        tile = (f'<figure><div class="ph"><span class="ph-icon">{PIC}</span>'
                f'{pg.s("ph.shot", ("Screenshot coming soon", "اسکرین شاٹ جلد آ رہا ہے"), tag="b")}</div></figure>')
        return f'''<section class="band-soft" id="screens">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("sh.eyebrow", ("Screens", "اسکرینز"), cls="eyebrow")}
      {pg.s("sh.title2", ("Screens from the app.", "ایپ کی اسکرینز۔"), tag="h2")}
      {pg.s("sh.sub2", ("Screenshots are on their way.", "اسکرین شاٹس جلد شامل کیے جائیں گے۔"), tag="p")}
    </div>
    <div class="shots shots-{p.get("shots_kind", "desktop")}">{tile * n}</div>
  </div>
</section>'''
    figs = "".join(
        f'<figure><a href="../assets/screens/{p["slug"]}/{f}" target="_blank" rel="noopener"><img src="../assets/screens/{p["slug"]}/{f}" alt="{html.escape(cap[0])}" loading="lazy"></a>{pg.s(f"shot{i}", cap, tag="figcaption")}</figure>'
        for i, (f, cap) in enumerate(shots, 1))
    return f'''<section class="band-soft" id="screens">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("sh.eyebrow", ("Screens", "اسکرینز"), cls="eyebrow")}
      {pg.s("sh.title", ("Real screens from the app.", "ایپ کی اصل اسکرینز۔"), tag="h2")}
      {pg.s("sh.sub", ("Screenshots taken from the working product. Tap any screen to open it full size.", "کام کرتی پروڈکٹ سے لیے گئے اسکرین شاٹس۔ بڑا دیکھنے کے لیے کسی بھی اسکرین پر ٹیپ کریں۔"), tag="p")}
    </div>
    <div class="shots shots-{p["shots_kind"]}">{figs}</div>
  </div>
</section>'''


DOCS = [
    # (file part after "<Product>-", title, description)
    ("Strengths-English", ("Main strengths", "نمایاں خوبیاں (انگریزی)"),
     ("What the product does best, on one page, in English.", "پروڈکٹ کی بہترین سہولیات ایک صفحے پر، انگریزی میں۔")),
    ("Khoobiyan", ("Main strengths in Roman Urdu", "نمایاں خوبیاں (رومن اردو)"),
     ("The same page in Roman Urdu, easy to share on WhatsApp.", "یہی صفحہ رومن اردو میں، واٹس ایپ پر بھیجنا آسان۔")),
    ("Technical-Information", ("Technical information", "تکنیکی معلومات"),
     ("How it is built, hosted, secured and backed up, in English.", "سافٹ ویئر کیسے بنا ہے، کہاں چلتا ہے، سیکیورٹی اور بیک اپ۔ انگریزی میں۔")),
]


def docs_block(pg, p):
    """Download cards for the PDF and PNG sheets in assets/docs/<slug>/."""
    cards = []
    for i, (part, title, desc) in enumerate(DOCS, 1):
        name = f"{p['name']}-{part}"
        if not (ROOT / "assets/docs" / p["slug"] / f"{name}.pdf").exists():
            continue
        base = f"../assets/docs/{p['slug']}/{name}"
        links = "".join(
            f'<a class="btn price-out" href="{base}.{ext}" download aria-label="{html.escape(p["name"] + " " + title[0])}, {ext.upper()}">'
            f'<span class="latin">{ext.upper()}</span> <span aria-hidden="true">↓</span></a>' for ext in ("pdf", "png"))
        cards.append(f'''<article class="doc">
      <a class="doc-pic" href="{base}.pdf" target="_blank" rel="noopener"><img src="{base}-thumb.webp" width="480" height="340" alt="{html.escape(p["name"] + ": " + title[0])}" loading="lazy"></a>
      {pg.s(f"doc{i}.t", title, tag="h3")}
      {pg.s(f"doc{i}.d", desc, tag="p")}
      <div class="doc-links">{links}</div>
    </article>''')
    if not cards:
        return ""
    return f'''<section id="downloads">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("dl.eyebrow", ("Downloads", "ڈاؤن لوڈ"), cls="eyebrow")}
      {pg.s("dl.title", ("Read it later or share it.", "بعد میں پڑھیں یا کسی کو بھیجیں۔"), tag="h2")}
      {pg.s("dl.sub", ("Free to download as a PDF or a picture.", "پی ڈی ایف یا تصویر کی صورت میں مفت ڈاؤن لوڈ کریں۔"), tag="p")}
    </div>
    <div class="docs">{"".join(cards)}</div>
  </div>
</section>'''


def soon_page(p):
    pg = Page()
    hero = f'''<section class="hero phero" style="padding:0">
  <canvas id="flow" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html#products" data-i18n="nav.products">Products</a><span>/</span><span class="latin">{p["name"]}</span></nav>
      {pg.s(f"tag.{p['key']}", p["tag"], cls="eyebrow")}
      <h1 class="latin">{p["name"]}</h1>
      {pg.s("p.title", p["title"], tag="p", cls="ptitle")}
      {pg.s("p.lede", p["lede"], tag="p", cls="lede")}
      <div class="ctas">
        <a class="btn btn-primary" href="#contact"><span data-i18n="soon.join">Join the launch list</span> <span class="arrow">→</span></a>
        {pg.s("st.soon", ("Coming soon", "جلد آ رہا ہے"), cls="soon")}
      </div>
    </div>
    <div class="soon-mark" aria-hidden="true"><span class="ico i-{p["key"]}">{svg_icon(p["key"])}</span></div>
  </div>
</section>'''
    pg.ur["soon.join"] = "لانچ لسٹ میں شامل ہوں"
    contact = f'''<section id="contact">
  <div class="wrap contact-grid">
    <div class="sec-head" style="margin:0">
      {pg.s("gc.eyebrow", ("Launch list", "لانچ لسٹ"), cls="eyebrow")}
      {pg.s("ms.title", ("Hear first when it launches.", "لانچ کی خبر سب سے پہلے پائیں۔"), tag="h2")}
      {pg.s("ms.sub", ("Leave your number and we will contact you with a demo when it is ready.", "اپنا نمبر دیں، تیار ہوتے ہی ہم ڈیمو کے لیے آپ سے رابطہ کریں گے۔"), tag="p")}
      {reach(pg)}
    </div>
    {form_block(pg, f"<option selected>{p['name']}</option>")}
  </div>
</section>'''
    body = "\n".join([hero, contact, others_block(pg, p["slug"])])
    return layout("../", f'{p["name"]} | {SITE}', p["lede"][0], body, pg.ur, f'pa-{p["key"]}')


def product_page(p):
    if p.get("status") == "soon":
        return soon_page(p)
    pg = Page()
    r = "../"
    cta, nav_cta = '<span data-i18n="hero.cta1">Book a free demo</span>', ""
    if p.get("trial"):
        cta = pg.s("trial.cta", (f"Start {p['trial']}-day free trial", f"{p['trial']} دن کا مفت ٹرائل شروع کریں"))
        nav_cta = pg.t("trial.nav", "Free trial", "مفت ٹرائل", tag="a", cls="btn btn-primary", attrs=' href="#contact"')
    see_prices = ("\n        " + pg.t("p.seeprices", "See prices", "قیمتیں دیکھیں", tag="a", cls="btn btn-ghost",
                                       attrs=' href="#pricing"')) if p.get("pricing") else ""
    hero = f'''<section class="hero phero" style="padding:0">
  <canvas id="flow" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html#products" data-i18n="nav.products">Products</a><span>/</span><span class="latin">{p["name"]}</span></nav>
      {pg.s(f"tag.{p['key']}", p["tag"], cls="eyebrow")}
      <h1 class="latin">{p["name"]}</h1>
      {pg.s("p.title", p["title"], tag="p", cls="ptitle")}
      {pg.s("p.lede", p["lede"], tag="p", cls="lede")}
      <div class="ctas">
        <a class="btn btn-primary" href="#contact">{cta} <span class="arrow">→</span></a>
        <a class="btn btn-ghost" href="#modules" data-i18n="p.seemods">See all modules</a>{see_prices}
      </div>
      {demo_line(pg, p)}
    </div>
    {hero_visual(pg, p)}
  </div>
</section>'''
    pg.ur["p.seemods"] = "تمام ماڈیولز دیکھیں"
    body = "\n".join(part for part in [
        hero,
        modules(pg, p["modules"], "m", ("Modules", "ماڈیولز"), p["mods_title"],
                ("Taken from the product itself: each item below is built and working.",
                 "یہ سب پروڈکٹ سے لیا گیا ہے: نیچے دی گئی ہر سہولت بنی ہوئی اور کام کر رہی ہے۔")),
        pricing_block(pg, p),
        video_block(pg, p),
        gallery(pg, p),
        docs_block(pg, p),
        who_block(pg, p["who"], p["who_title"]),
        contact_block(pg, p["name"], p.get("trial", 0)),
        others_block(pg, p["slug"]),
    ] if part)
    title, desc = p["seo"]  # what people type into Google, then the product name
    return layout(r, title, desc, body, pg.ur, f'pa-{p["key"]}', nav_cta)


def custom_page():
    c = C.CUSTOM
    pg = Page()
    flow = "".join(
        f'<div><span class="ico">{svg_icon(ic)}</span><span>{pg.s(f"if{i}.t", t, tag="b")}{pg.s(f"if{i}.d", d, tag="small")}</span></div>'
        for i, (ic, t, d) in enumerate(c["flow"], 1))
    hero = f'''<section class="hero phero" style="padding:0">
  <canvas id="flow" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html#products" data-i18n="nav.products">Products</a><span>/</span><span data-i18n="nav.custom">Custom Software</span></nav>
      {pg.s("tag.custom", c["tag"], cls="eyebrow")}
      <h1 data-i18n="nav.custom">Custom Software</h1>
      {pg.s("p.title", c["title"], tag="p", cls="ptitle")}
      {pg.s("p.lede", c["lede"], tag="p", cls="lede")}
      <div class="ctas">
        <a class="btn btn-primary" href="#contact"><span data-i18n="p5.cta">Share your idea</span> <span class="arrow">→</span></a>
        <a class="btn btn-ghost" href="#modules" data-i18n="cs.what">What we build</a>
      </div>
    </div>
    <div class="ideaflow">{flow}</div>
  </div>
</section>'''
    pg.ur["cs.what"] = "ہم کیا بناتے ہیں"
    steps = "".join(f'<li>{pg.s(f"s{i}.t", s[0], tag="h3")}{pg.s(f"s{i}.d", s[1], tag="p")}</li>'
                    for i, s in enumerate(C.STEPS, 1))
    process = f'''<section class="process">
  <div class="wrap">
    <div class="sec-head">
      {pg.s("s.eyebrow", ("How it works", "طریقۂ کار"), cls="eyebrow")}
      {pg.s("s.title", ("From your idea to a working product.", "آپ کے آئیڈیا سے مکمل پروڈکٹ تک۔"), tag="h2")}
    </div>
    <ol class="steps">{steps}</ol>
  </div>
</section>'''
    budget = "".join(pg.s(f"b{i}", b, tag="option") for i, b in enumerate(c["budgets"], 1))
    timeline = "".join(pg.s(f"tl{i}", b, tag="option") for i, b in enumerate(c["timelines"], 1))
    extra = f'''<div class="f2">
        <label for="f-budget">{pg.s("f.budget", ("Budget", "بجٹ"))}<select id="f-budget">{budget}</select></label>
        <label for="f-time">{pg.s("f.time", ("When do you need it?", "کب تک چاہیے؟"))}<select id="f-time">{timeline}</select></label>
      </div>'''
    opts = "".join(pg.s(f"kind{i}", k[0], tag="option") for i, k in enumerate(c["services"], 1))
    contact = f'''<section id="contact">
  <div class="wrap contact-grid">
    <div class="sec-head" style="margin:0">
      {pg.s("c.eyebrow", ("Share your idea", "اپنا آئیڈیا بتائیں"), cls="eyebrow")}
      {pg.s("cs.ctitle", ("Tell us what you want to build.", "بتائیں آپ کیا بنانا چاہتے ہیں۔"), tag="h2")}
      {pg.s("cs.csub", ("Describe it in your own words. We reply with questions, a plan and a clear price.", "اپنے الفاظ میں بتائیں۔ ہم سوالات، ایک پلان اور واضح قیمت کے ساتھ جواب دیں گے۔"), tag="p")}
      {reach(pg)}
    </div>
    {form_block(pg, opts, extra).replace('data-i18n="f.product">Product', 'data-i18n="f.kind">What do you need')}
  </div>
</section>'''
    pg.ur["f.kind"] = "آپ کو کیا چاہیے"
    body = "\n".join([
        hero,
        modules(pg, c["services"], "sv", ("What we build", "ہم کیا بناتے ہیں"),
                ("Software shaped around your business.", "آپ کے کاروبار کے مطابق سافٹ ویئر۔"),
                ("Every project starts from your idea, not from a template.",
                 "ہر پروجیکٹ آپ کے آئیڈیا سے شروع ہوتا ہے، کسی ٹیمپلیٹ سے نہیں۔")),
        process, contact, others_block(pg, "custom-software"),
    ])
    return layout("../", f"Custom Software | {SITE}", c["lede"][0], body, pg.ur, "pa-custom")


def store_button(g):
    st = g.get("store")
    if st:
        return (f'<a class="btn btn-primary" href="{st["url"]}" target="_blank" rel="noopener">'
                f'<span data-i18n="g.store">{html.escape(st["label"][0])}</span> <span class="arrow">↗</span></a>')
    return '<a class="btn btn-primary" href="#contact"><span data-i18n="g.notify">Get the game</span> <span class="arrow">→</span></a>'


def game_page(g, art):
    hero_art = (f'<img src="../assets/screens/{g["slug"]}/{g["hero"]}" alt="{html.escape(g["name"])}">'
                if g.get("hero") else art)
    pg = Page()
    hero = f'''<section class="hero phero" style="padding:0">
  <canvas id="flow" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html#games" data-i18n="nav.games">Games</a><span>/</span><span class="latin">{g["name"]}</span></nav>
      {pg.s("g.genre", g["genre"], cls="eyebrow")}
      <h1 class="latin">{g["name"]}</h1>
      {pg.s("p.title", g["title"], tag="p", cls="ptitle")}
      {pg.s("p.lede", g["lede"], tag="p", cls="lede")}
      <div class="ctas">
        {store_button(g)}
        {pg.s("g.status", g["status"], cls="soon")}
      </div>
      <div class="plats">{"".join(f"<span>{p}</span>" for p in g["platforms"])}</div>
    </div>
    <div class="art-big">{hero_art}</div>
  </div>
</section>'''
    pg.ur["g.notify"] = "گیم حاصل کریں"
    if g.get("store"):
        pg.ur["g.store"] = g["store"]["label"][1]
    contact = f'''<section id="contact">
  <div class="wrap contact-grid">
    <div class="sec-head" style="margin:0">
      {pg.s("gc.eyebrow", (("Launch list", "لانچ لسٹ") if g.get("store") else ("Get the game", "گیم حاصل کریں")), cls="eyebrow")}
      {pg.s("gc.title", (("Hear about new levels.", "نئے لیولز کی خبر پائیں۔") if g.get("store") else ("Want to play?", "کھیلنا چاہتے ہیں؟")), tag="h2")}
      {pg.s("gc.sub", (("Leave your number and we will message you about downloads and updates.", "اپنا نمبر دیں، ڈاؤن لوڈ اور اپڈیٹس کے بارے میں ہم آپ کو پیغام بھیجیں گے۔") if g.get("store") else ("Leave your number and we will message you about how to get the game.", "اپنا نمبر دیں، گیم حاصل کرنے کا طریقہ ہم آپ کو پیغام میں بتائیں گے۔")), tag="p")}
      {reach(pg)}
    </div>
    {form_block(pg, f"<option selected>{g['name']}</option>")}
  </div>
</section>'''
    body = "\n".join([
        hero,
        modules(pg, g["features"], "gf", ("Gameplay", "گیم پلے"), g["feat_title"],
                g.get("built_by", ("Built by the TechFlow Minds game team with the Godot engine.",
                                   "ٹیک فلو مائنڈز کی گیم ٹیم نے گوڈو انجن سے بنایا۔"))),
        video_block(pg, g),
        gallery(pg, g),
        contact,
    ])
    return layout("../", f'{g["name"]} | {SITE}', g["lede"][0], body, pg.ur, f'pa-{g["key"]}')


def set_topic(t):
    global TOPIC
    TOPIC = t


def for_search_engines():
    """Give every page its one official address, and write sitemap.xml and robots.txt.

    Runs before the "moved" pages are written, so those stay out of the sitemap.
    """
    urls = []
    for f in sorted(OUT.rglob("*.html"), key=lambda f: (f.name != "index.html", f.parent.name != "products", f.name)):
        path = f.relative_to(OUT).as_posix()
        url = f"{SITE_URL}/" if path == "index.html" else f"{SITE_URL}/{path}"
        urls.append(url)
        tags = f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n</head>'
        f.write_text(f.read_text().replace("</head>", tags, 1))
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "products").mkdir(parents=True)
    (OUT / "games").mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")

    set_topic("TechFlow Minds products")
    home = (ROOT / "src/home.html").read_text()
    home = home.replace("<!--REACH-->", reach(Page()))
    home_ur = dict(C.COMMON_UR)
    home_ur.update(json.loads((ROOT / "src/home.ur.json").read_text()))
    (OUT / "index.html").write_text(layout(
        "", f"{SITE} | ERP software, games and custom software",
        "TechFlow Minds builds TradeFlowERP, RestaurantERP, EduFlowERP, MedFlowERP and PharmacyFlow, plus games and custom software.",
        home, home_ur))

    for p in C.PRODUCTS:
        set_topic(p["name"])
        (OUT / "products" / f'{p["slug"]}.html').write_text(product_page(p))
    set_topic("Custom Software")
    (OUT / "products/custom-software.html").write_text(custom_page())

    for n, g in enumerate(C.GAMES, 1):
        # The fallback artwork is the inline SVG on the home page's card for this game (class "g<n>").
        m = re.search(r'<article class="game g%d">.*?<div class="art">\s*(<svg.*?</svg>|<img[^>]*>)' % n, home, re.S)
        art = m.group(1) if m else ""
        set_topic(g["name"])
        (OUT / "games" / f'{g["slug"]}.html').write_text(game_page(g, art))
    for_search_engines()
    # A small page at each old address sends visitors on, so links shared earlier keep working.
    for old, new in C.MOVED_PAGES.items():
        (OUT / f"{old}.html").write_text(
            f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{SITE}</title>'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="https://techflowminds.com/{new}.html">'
            f'<meta http-equiv="refresh" content="0; url=/{new}.html"></head>'
            f'<body><a href="/{new}.html">This page has moved</a></body></html>\n')
    print("Built", sum(1 for _ in OUT.rglob("*.html")), "pages into", OUT)


if __name__ == "__main__":
    main()
