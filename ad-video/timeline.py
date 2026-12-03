"""Builds the scene timeline from the voice-over segments (vo.json + mp3 durations)."""
import json, subprocess
INTRO = 1.4
GAP_AFTER = {"q": .45, "retail": .25, "inst": .45, "sol": .5, "brand": .45, "trial": .45, "grow": .45, "cta": 0}
END_HOLD = 4.0
ROMAN = {
 "q": "Kya aapko apne business ke liye ek behtareen software ki zaroorat hai?",
 "retail": ["Chahe aap Garments Store, Footwear, Grocery Store, Supermarket, Medical Store, Cosmetics Shop, Mobile & Electronics Store",
            "ya Wholesale, Distribution aur Manufacturing ka business chala rahe hon,"],
 "inst": "ya koi School, College, University, Restaurant, BBQ, Hotel, Hospital ya Clinic —",
 "sol": "TechFlow Minds ke paas aapki zarooriyat ke mutabiq behtareen software solutions mojood hain.",
 "brand": "TechFlow Minds – Aik Ba-Etimad Software Company!",
 "trial": "Aaj hi 14 din ka FREE TRIAL hasil karein aur khud hamare software ki salahiyaton ko azmaein.",
 "grow": "Apne business ko Easy, Fast aur Kamyab banane mein der na karein.",
 "cta": "Mazeed maloomat ke liye abhi Call, WhatsApp karein ya hamari website visit karein.",
}
def dur(p):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def build():
    segs = json.load(open("build/vo.json"))
    t, out = INTRO, []
    for s in segs:
        d = dur(f"build/vo_{s['key']}.mp3")
        out.append({"key": s["key"], "start": round(t,3), "dur": round(d,3), "words": s["words"], "roman": ROMAN[s["key"]]})
        t += d + GAP_AFTER[s["key"]]
    total = t + END_HOLD
    return {"segments": out, "total": round(total,3), "intro": INTRO}
if __name__ == "__main__":
    tl = build(); json.dump(tl, open("build/timeline.json","w"), ensure_ascii=False, indent=1)
    print("total", tl["total"]); [print(s["key"], s["start"], s["dur"]) for s in tl["segments"]]
