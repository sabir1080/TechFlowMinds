"""Renders page.html frame by frame with Playwright and pipes the frames into ffmpeg."""
import json, subprocess, sys, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent; A = ROOT.parent / "assets"
VERT = "--vertical" in sys.argv
if VERT: sys.argv.remove("--vertical")
W, H, FPS = (1080, 1920, 30) if VERT else (1920, 1080, 30)
tl = json.load(open(ROOT/"build/timeline.json"))
icons = {f.stem: f.read_text().replace('width="24"','').replace('height="24"','') for f in (ROOT/"build/lucide/package/icons").glob("*.svg")}
used = {"shirt","footprints","shopping-basket","shopping-cart","pill","sparkles","smartphone","warehouse","truck","factory","school","graduation-cap","landmark","utensils-crossed","flame","hotel","hospital","stethoscope","phone","message-circle","globe","shield-check","gift","zap","rocket","trending-up"}
html = (ROOT/"page.html").read_text()
for k, v in {"LOGO_MARK": A/"img/logo-mark.png", "LOGO_FULL": A/"img/logo-full-white.png",
             "SHOT_TRADE": A/"screens/tradeflowerp/screen-02.webp", "SHOT_REST": A/"screens/restauranterp/pos.webp",
             "SHOT_EDU": A/"screens/eduflowerp/first-setup-dashboard.webp"}.items():
    html = html.replace(k, v.as_uri())
html = html.replace("TIMELINE_JSON", json.dumps(tl, ensure_ascii=False)).replace("ICONS_JSON", json.dumps({k: icons[k] for k in used}))
if VERT: html = html.replace("<body>", '<body class="v">')
page_path = ROOT/("build/page_built_v.html" if VERT else "build/page_built.html"); page_path.write_text(html)

def main(out, only=None):
    n = int(tl["total"]*FPS)
    frames = range(n) if only is None else only
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(page_path.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        if only is not None:
            for f in frames:
                pg.evaluate(f"render({f/FPS})"); pg.screenshot(path=str(ROOT/f"build/peek/{'v' if VERT else 'f'}_{f:05d}.png"))
            return
        ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-",
                               "-c:v","libx264","-preset","slow","-crf","16","-pix_fmt","yuv420p",str(out)], stdin=subprocess.PIPE)
        for f in frames:
            pg.evaluate(f"render({f/FPS})"); ff.stdin.write(pg.screenshot(type="png"))
            if f % 150 == 0: print(f"{f}/{n}", flush=True)
        ff.stdin.close(); ff.wait(); b.close()

if __name__ == "__main__":
    if sys.argv[1] == "peek": main(None, [int(x) for x in sys.argv[2:]])
    else: main(sys.argv[1])
