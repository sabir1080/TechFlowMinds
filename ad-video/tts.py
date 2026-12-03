import asyncio, json, os, sys, edge_tts
VOICE = "ur-PK-AsadNeural"
SEGS = [
 ("q",    "کیا آپ کو اپنے بزنس کے لیے ایک بہترین سافٹ ویئر کی ضرورت ہے؟"),
 ("retail","چاہے آپ گارمنٹس اسٹور، فُٹ ویئر، گروسری اسٹور، سپر مارکیٹ، میڈیکل اسٹور، کاسمیٹکس شاپ، موبائل اینڈ الیکٹرانکس اسٹور، یا ہول سیل، ڈسٹری بیوشن اور مینوفیکچرنگ کا بزنس چلا رہے ہوں،"),
 ("inst", "یا کوئی اسکول، کالج، یونیورسٹی، ریسٹورنٹ، بی بی کیو، ہوٹل، ہسپتال یا کلینک،"),
 ("sol",  "ٹیک فلو مائنڈز کے پاس آپ کی ضروریات کے مطابق بہترین سافٹ ویئر سلوشنز موجود ہیں۔"),
 ("brand","ٹیک فلو مائنڈز۔ ایک با اعتماد سافٹ ویئر کمپنی!"),
 ("trial","آج ہی چودہ دن کا فری ٹرائل حاصل کریں، اور خود ہمارے سافٹ ویئر کی صلاحیتوں کو آزمائیں۔"),
 ("grow", "اپنے بزنس کو ایزی، فاسٹ اور کامیاب بنانے میں دیر نہ کریں۔"),
 ("cta",  "مزید معلومات کے لیے ابھی کال، یا واٹس ایپ کریں، یا ہماری ویب سائٹ وزٹ کریں۔"),
]
async def one(key, text):
    c = edge_tts.Communicate(text, VOICE, rate="+4%", pitch="+0Hz", boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
    words, audio = [], bytearray()
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            words.append({"t": ch["offset"]/1e7, "d": ch["duration"]/1e7, "w": ch["text"]})
    open(f"build/vo_{key}.mp3","wb").write(audio)
    return {"key": key, "text": text, "words": words}
async def main():
    out = [await one(k, t) for k, t in SEGS]
    json.dump(out, open("build/vo.json","w"), ensure_ascii=False, indent=1)
asyncio.run(main())
