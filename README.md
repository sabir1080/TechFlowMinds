# TechFlow Minds

Company website and product showcase for **TechFlow Minds**.

Live: **https://techflowminds.com** · WhatsApp [0345 323 1545](https://wa.me/923453231545) · techflowminds@gmail.com · [Facebook](https://www.facebook.com/1178258532042143) · [YouTube](https://www.youtube.com/@TechFlowMinds1)

## Products

| Product | For | Main strengths |
|---|---|---|
| [PharmacyFlow](https://techflowminds.com/products/pharmacyflow.html) | Pharmacies, medical stores | 21,000+ DRAP medicines ready, expiry-first billing, items filled from a photo of the box, PIN on every change, udhaar khata, billing without internet, Roman Urdu / English |
| [RestaurantERP](https://techflowminds.com/products/restauranterp.html) | Restaurants, cafés, fast food | Manager PIN on discounts, voids and refunds, tickets per kitchen station, recipe-based food cost, delivery and Foodpanda, 19 reports, Urdu / English |
| [EduFlowERP](https://techflowminds.com/products/eduflowerp.html) | Schools, colleges, academies | Bulk fee bills and online payment, attendance, report cards, parent and student portals, payroll, 30-day recycle bin |
| [TradeFlowERP](https://techflowminds.com/products/tradeflowerp.html) | Traders, distributors, retail | Double-entry accounts from every bill, several warehouses, POS, salesmen, returns and reversals with an audit log, several businesses |
| [MedFlowERP](https://techflowminds.com/products/medflowerp.html) | Hospitals, clinics | Tokens and TV queue, Urdu prescriptions, pharmacy, lab with QR reports, wards and running bill, Sehat Card and panels, works offline |
| [Custom Software](https://techflowminds.com/products/custom-software.html) | Any business | Web apps, mobile apps and AI tools built to order |
| [Cyber Coins Adventure](https://techflowminds.com/games/cyber-coins-adventure.html), [Bat Force Strike](https://techflowminds.com/games/bat-force-strike.html) | Players | Games by TechFlow Minds |

Each product page is generated from `content.py` into `public/products/<slug>.html` (games: `public/games/`).

Every page has an **English / اردو** toggle (Urdu switches the page to right-to-left with a Nastaliq font), works in light and dark mode, and is responsive down to phone width.

## Structure

```
content.py        All page text (English + Urdu pairs) for product, custom and game pages
src/home.html     Home page body
src/home.ur.json  Urdu strings for the home page
assets/           Shared CSS, JS (language toggle, hero animation, forms) and logo
build.py          Generates the static site into public/
public/           Built site, ready to host (committed so it can be served directly)
```

## Adding screenshots and videos

Pages without screenshots or a video show dashed "coming soon" placeholders.

**Screenshots:** copy the images (WebP, PNG or JPG) into `assets/screens/<slug>/`, then list them in
that product's `shots` in `content.py`:

```python
"shots": [
    ("pos.webp", ("Point of sale", "پوائنٹ آف سیل")),
    ("kitchen.webp", ("Kitchen display", "کچن ڈسپلے")),
],
```

The first screenshot also replaces the sample dashboard in the page header.
Use `"shots_kind": "desktop"` for wide screens and `"phone"` for mobile screens.

**Video:** either put an MP4 in `assets/video/` or use a YouTube video:

```python
"video": {"file": "assets/video/restauranterp.mp4", "poster": "assets/video/restauranterp.jpg"},
# or
"video": {"youtube": "VIDEO_ID", "poster": "assets/video/restauranterp.jpg"},
# upright (4:5) video:
"video": {"file": "assets/video/pharmacyflow.mp4", "poster": "assets/video/pharmacyflow.jpg", "portrait": True, "label": ("English", "Urdu")},
# a second, short upright video next to it (both then need a "label"):
"ad": {"file": "assets/video/pharmacyflow-ad-40s-en.mp4", "poster": "assets/video/pharmacyflow-ad-40s-en.jpg", "label": ("English", "Urdu")},
# an upright 9:16 video shown above them (leave out "tall" for a wide 16:9 video):
"presenter": {"file": "assets/video/medflowerp-presenter-ur-2.mp4", "poster": "assets/video/medflowerp-presenter-ur-2.jpg", "tall": True, "label": ("English", "Urdu")},
```

Prefer YouTube: it works for `video`, `ad` and `presenter`, and keeps video traffic off the site's hosting.
Keep every video file under 25 MB (the site runs on Cloudflare, whose limit per file is 25 MiB).

| Page | Screenshot folder | Has screenshots |
|---|---|---|
| TradeFlowERP | `assets/screens/tradeflowerp/` | yes (12) |
| RestaurantERP | `assets/screens/restauranterp/` | yes (12, from the demo data) |
| EduFlowERP | `assets/screens/eduflowerp/` | yes (10) |
| MedFlowERP | `assets/screens/medflowerp/` | yes (10, from the demo hospital) |
| PharmacyFlow | `assets/screens/pharmacyflow/` | yes (12, from a demo medical store with a month of sample bills) |
| Cyber Coins Adventure | `assets/screens/cyber-coins-adventure/` | yes (6) |
| Bat Force Strike | `assets/screens/bat-force-strike/` | yes (6) |

A page without a `video` entry shows the video placeholder; set `"portrait": True` for an upright video. Run `python3 build.py` after any change.

## Logo files (`assets/img/`)

Made from the official TechFlow-Minds logo. The butterfly is traced to a vector from the owner's transparent PNG
(gradient colours sampled from it); the words are set in the logo's typeface, Ubuntu Bold ("TechFlow-Minds") and
Ubuntu Condensed ("Software Company"), converted to outlines. Every PNG below is rendered from these vectors.

| File | Size | Used for |
|---|---|---|
| `logo-mark.svg` | vector | Header and footer (sharp at any size); the dark bands would hide the logo's dark red text, so only the butterfly is used there |
| `logo-full.svg` | vector | Full logo, for print, PDFs, brochures |
| `logo-mark.png` | 1024 x 1024, transparent | Butterfly mark as an image |
| `logo-full.png` | 1464 x 1860, transparent | Full logo for light backgrounds |
| `logo-full-white.png` | 1664 x 2060, white | Full logo on white |
| `og-image.png` | 1200 x 630 | Preview when a link is shared on WhatsApp, Facebook, etc. |
| `favicon.svg`, `favicon-32.png`, `favicon-64.png` | | Browser tab icon |
| `apple-touch-icon.png`, `icon-512.png` | 180, 512 | Phone home-screen icons, on white |
| `profile-picture.png` | 1024 x 1024, white | Profile picture for Gmail / Google, WhatsApp and social accounts (butterfly kept clear of the round crop) |

## Build

```bash
python3 build.py        # Python 3.8+, no dependencies
```

Open `public/index.html` in a browser to preview.

Each product's `seo` in `content.py` is its Google title (60 letters at most) and description (155 at most).
The build also writes `sitemap.xml` (every page except the "moved" ones) and `robots.txt`, and gives each page a
`canonical` address, so a new page reaches Google's list by itself.

## Downloads (strengths and technical sheets)

Each product page shows a Downloads section when these files exist in `assets/docs/<slug>/`, each as `.pdf`, `.png`
and `-thumb.webp` (480x340 preview): `<Product>-Strengths-English`, `<Product>-Khoobiyan` (Roman Urdu) and
`<Product>-Technical-Information`. To update a sheet, replace the files and run `python3 build.py`.

## Deploy

Live at **https://techflowminds.com** (`www.techflowminds.com` redirects to it). Hosted on Render as the static site `techflowminds` (also https://techflowminds.onrender.com), publish directory `public`, auto-deploy from `main`. The domain is registered at Cloudflare. DNS: an A record `@ -> 216.24.57.1` and a CNAME `www -> techflowminds.onrender.com`, both **proxied** through Cloudflare, with SSL/TLS mode **Full (Strict)**. Render issued its own certificate first (with the records DNS only), and Cloudflare now validates it. The proxy is needed: with DNS only, HTTPS connections from Pakistani networks to Render were reset. If the site ever shows Cloudflare error 525/526, check the certificate under Render -> Settings -> Custom Domains; never use the Flexible mode.


`public/` is a plain static site. Host it on Render (Static Site, publish directory `public`), Netlify, Vercel or GitHub Pages.

## Not done yet

- Forms open WhatsApp (+92 345 3231545) with the visitor's message filled in; the site has no backend.
- Bat Force Strike has no video yet, so its page shows the placeholder.
