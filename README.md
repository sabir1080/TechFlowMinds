# TechFlow Minds

Company website and product showcase for **TechFlow Minds**.

| Product | Page |
|---|---|
| TradeFlowERP (trading & distribution) | `public/products/tradeflowerp.html` |
| RestaurantERP (restaurants & cafés) | `public/products/restauranterp.html` |
| EduFlowERP (schools & colleges) | `public/products/eduflowerp.html` |
| MedFlowERP (hospitals & clinics) | `public/products/medflowerp.html` |
| PharmacyFlow (pharmacies & medical stores) | `public/products/pharmacyflow.html` |
| Custom Software | `public/products/custom-software.html` |
| Cyber Coins Adventure (game) | `public/games/cyber-coins-adventure.html` |
| Bat Force Strikes (game) | `public/games/bat-force-strikes.html` |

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
"video": {"youtube": "VIDEO_ID"},
# upright (4:5) video:
"video": {"file": "assets/video/pharmacyflow.mp4", "poster": "assets/video/pharmacyflow.jpg", "portrait": True},
```

| Page | Screenshot folder | Has screenshots |
|---|---|---|
| TradeFlowERP | `assets/screens/tradeflowerp/` | yes (12) |
| RestaurantERP | `assets/screens/restauranterp/` | yes (12, from the demo data) |
| EduFlowERP | `assets/screens/eduflowerp/` | yes (10) |
| MedFlowERP | `assets/screens/medflowerp/` | yes (10, from the demo hospital) |
| PharmacyFlow | `assets/screens/pharmacyflow/` | yes (12, from a demo medical store with a month of sample bills) |
| Cyber Coins Adventure | `assets/screens/cyber-coins-adventure/` | yes (6) |
| Bat Force Strikes | `assets/screens/bat-force-strikes/` | yes (6) |

Cyber Coins Adventure has its YouTube trailer and PharmacyFlow has its 4:5 ad video (`assets/video/pharmacyflow.mp4`, set `"portrait": True` for an upright video); the other pages still show the video placeholder. Run `python3 build.py` after any change.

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

## Downloads (strengths and technical sheets)

Each product page shows a Downloads section when these files exist in `assets/docs/<slug>/`, each as `.pdf`, `.png`
and `-thumb.webp` (480x340 preview): `<Product>-Strengths-English`, `<Product>-Khoobiyan` (Roman Urdu) and
`<Product>-Technical-Information`. To update a sheet, replace the files and run `python3 build.py`.

## Deploy

Live at **https://techflowminds.com** (`www.techflowminds.com` redirects to it). Hosted on Render as the static site `techflowminds` (also https://techflowminds.onrender.com), publish directory `public`, auto-deploy from `main`. The domain is registered at Cloudflare. DNS: an A record `@ -> 216.24.57.1` and a CNAME `www -> techflowminds.onrender.com`, both **proxied** through Cloudflare, with SSL/TLS mode **Full (Strict)**. Render issued its own certificate first (with the records DNS only), and Cloudflare now validates it. The proxy is needed: with DNS only, HTTPS connections from Pakistani networks to Render were reset. If the site ever shows Cloudflare error 525/526, check the certificate under Render -> Settings -> Custom Domains; never use the Flexible mode.


`public/` is a plain static site. Host it on Render (Static Site, publish directory `public`), Netlify, Vercel or GitHub Pages.

## Not done yet

- Forms open WhatsApp (+92 345 3231545) with the visitor's message filled in; the site has no backend.
- Bat Force Strikes screenshots and most videos still use placeholders (see above).
