# TechFlow Minds

Company website and product showcase for **TechFlow Minds**.

| Product | Page |
|---|---|
| TradeFlowERP (trading & distribution) | `public/products/tradeflowerp.html` |
| RestaurantERP (restaurants & cafés) | `public/products/restauranterp.html` |
| EduFlowERP (schools & colleges) | `public/products/eduflowerp.html` |
| MedFlowERP (hospitals & clinics) | `public/products/medflowerp.html` |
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

## Build

```bash
python3 build.py        # Python 3.8+, no dependencies
```

Open `public/index.html` in a browser to preview.

## Deploy

`public/` is a plain static site. Host it on Render (Static Site, publish directory `public`), Netlify, Vercel or GitHub Pages.

## Not done yet

- Forms are previews only; connect them to email/WhatsApp before going live.
- Dashboard figures on product pages are sample data and are labelled as such.
- The logo in `assets/img/` is a placeholder until the final brand logo is provided.
