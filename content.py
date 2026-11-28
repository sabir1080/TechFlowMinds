"""Site content for TechFlow Minds. Every string is an (English, Urdu) pair.

Edit text here, then run `python3 build.py`. Dashboard figures on product pages are
sample data for the preview screens and are labelled as such on the page.
"""

COMMON_UR = {
    "nav.products": "پروڈکٹس", "nav.games": "گیمز", "nav.custom": "کسٹم سافٹ ویئر",
    "nav.why": "ہم کیوں", "nav.contact": "رابطہ", "nav.demo": "ڈیمو بک کریں",
    "hero.cta1": "مفت ڈیمو بک کریں", "p5.cta": "اپنا آئیڈیا بتائیں",
    "f.send": "درخواست بھیجیں",
    "f.note": "یہ صرف پریویو ہے۔ سائٹ لائیو ہونے پر یہ فارم درخواستیں بھیجے گا۔",
    "foot": "© 2026 ٹیک فلو مائنڈز۔ جملہ حقوق محفوظ ہیں۔",
}

CONTACT_AFTER = [
    ("We call you back within one working day.", "ہم ایک کاروباری دن کے اندر آپ کو کال کریں گے۔"),
    ("We show you a live demo on video call or at your office.", "ویڈیو کال یا آپ کے دفتر میں لائیو ڈیمو دکھائیں گے۔"),
    ("You get a clear price before anything starts.", "کام شروع ہونے سے پہلے آپ کو واضح قیمت بتائی جائے گی۔"),
]

STEPS = [
    (("Share the idea", "آئیڈیا بتائیں"), ("A short call to understand what you need.", "ایک مختصر کال تاکہ ہم آپ کی ضرورت سمجھ سکیں۔")),
    (("Design", "ڈیزائن"), ("We show you the screens before writing any code.", "کوڈ لکھنے سے پہلے ہم آپ کو اسکرینز دکھاتے ہیں۔")),
    (("Build", "تیاری"), ("Weekly updates you can test yourself.", "ہر ہفتے اپڈیٹ جو آپ خود چیک کر سکیں۔")),
    (("Launch and support", "لانچ اور سپورٹ"), ("We go live with you and stay on for support.", "ہم آپ کے ساتھ لائیو ہوتے ہیں اور سپورٹ جاری رکھتے ہیں۔")),
]

OK, WARN, INFO = "ok", "warn", "info"

PRODUCTS = [
    {
        "key": "trade", "slug": "tradeflowerp", "name": "TradeFlowERP",
        "tag": ("Trading & distribution", "تجارت اور ڈسٹری بیوشن"),
        "title": ("Run your trading business from one screen.", "اپنا تجارتی کاروبار ایک اسکرین سے چلائیں۔"),
        "lede": ("TradeFlowERP brings purchases, sales, warehouses, customer and supplier ledgers and accounts together, so you always know your stock, your cash and who owes you.",
                 "ٹریڈ فلو ERP خرید، فروخت، گودام، کسٹمر اور سپلائر لیجر اور اکاؤنٹس کو ایک جگہ لاتا ہے، تاکہ آپ کو ہر وقت اپنا اسٹاک، کیش اور واجب الادا رقم معلوم رہے۔"),
        "mods_title": ("Everything a trading business runs on.", "تجارتی کاروبار کی ہر ضرورت۔"),
        "modules": [
            (("Purchases", "خریداری"), ("Purchase orders, goods received and supplier bills.", "پرچیز آرڈر، مال کی وصولی اور سپلائر کے بل۔")),
            (("Sales & invoicing", "سیل اور انوائسنگ"), ("Quotations, sales orders, invoices and returns.", "کوٹیشن، سیل آرڈر، انوائس اور واپسی۔")),
            (("Inventory", "انوینٹری"), ("Stock in every warehouse, transfers, batches and low-stock alerts.", "ہر گودام کا اسٹاک، ٹرانسفر، بیچ اور کم اسٹاک الرٹ۔")),
            (("Ledgers", "لیجر"), ("Customer and supplier balances with ageing.", "کسٹمر اور سپلائر کے بیلنس، مدت کے حساب سے۔")),
            (("Accounts", "اکاؤنٹس"), ("Cash book, bank, expenses and a full general ledger.", "کیش بک، بینک، اخراجات اور مکمل جنرل لیجر۔")),
            (("Reports", "رپورٹس"), ("Profit and loss, balance sheet, and sales by product and salesman.", "نفع و نقصان، بیلنس شیٹ، اور پروڈکٹ اور سیلزمین کے حساب سے سیل۔")),
        ],
        "who_title": ("Made for businesses that buy and sell every day.", "ان کاروباروں کے لیے جو روز خرید و فروخت کرتے ہیں۔"),
        "who": [("Wholesalers", "ہول سیلرز"), ("Distributors", "ڈسٹری بیوٹرز"), ("Retail chains", "ریٹیل چینز"), ("Importers", "امپورٹرز")],
        "kpis": [(("Today's sales", "آج کی سیل"), "Rs 482,300"), (("Stock value", "اسٹاک کی مالیت"), "Rs 12.4M"), (("Receivables", "وصولیاں"), "Rs 1.9M")],
        "spark": [32, 41, 38, 52, 47, 58, 55, 66, 61, 72, 69, 80],
        "cols": [("Invoice", "انوائس"), ("Customer", "کسٹمر"), ("Amount", "رقم"), ("Status", "اسٹیٹس")],
        "rows": [
            ("INV-1042", "Al-Noor Traders", "86,500", (OK, "Paid", "ادا شدہ")),
            ("INV-1041", "City Mart", "142,000", (WARN, "Due", "باقی")),
            ("INV-1040", "Khan Brothers", "54,250", (OK, "Paid", "ادا شدہ")),
            ("INV-1039", "Star Distributors", "210,900", (INFO, "Partial", "جزوی")),
        ],
    },
    {
        "key": "rest", "slug": "restauranterp", "name": "RestaurantERP",
        "tag": ("Restaurants & cafés", "ریسٹورنٹ اور کیفے"),
        "title": ("From order to kitchen to cash, in one flow.", "آرڈر سے کچن اور کیش تک، سب ایک ہی بہاؤ میں۔"),
        "lede": ("RestaurantERP runs your POS, kitchen, stock and branches together, and pulls Foodpanda orders straight into the system so nothing is typed twice.",
                 "ریسٹورنٹ ERP آپ کا POS، کچن، اسٹاک اور برانچیں ایک ساتھ چلاتا ہے، اور فوڈ پانڈا کے آرڈرز سیدھے سسٹم میں لاتا ہے تاکہ کچھ بھی دوبارہ ٹائپ نہ کرنا پڑے۔"),
        "mods_title": ("Built for a busy service.", "مصروف سروس کے لیے تیار۔"),
        "modules": [
            (("POS", "POS"), ("Fast billing for dine-in, takeaway and delivery, with table management.", "ڈائن اِن، ٹیک اوے اور ڈیلیوری کے لیے تیز بلنگ، ٹیبل مینجمنٹ کے ساتھ۔")),
            (("Kitchen display", "کچن ڈسپلے"), ("Orders appear on the kitchen screen the moment they are placed.", "آرڈر لگتے ہی کچن کی اسکرین پر نظر آتا ہے۔")),
            (("Foodpanda orders", "فوڈ پانڈا آرڈرز"), ("Online orders arrive in the POS automatically.", "آن لائن آرڈرز خود بخود POS میں آ جاتے ہیں۔")),
            (("Recipes & stock", "ریسیپی اور اسٹاک"), ("Every sale deducts ingredients, so you see your real food cost.", "ہر سیل پر اجزاء خود کم ہوتے ہیں، تاکہ اصل فوڈ کاسٹ نظر آئے۔")),
            (("Branches", "برانچیں"), ("Menus, prices and reports for every branch from head office.", "ہیڈ آفس سے ہر برانچ کے مینیو، قیمتیں اور رپورٹس۔")),
            (("Cash closing", "کیش کلوزنگ"), ("Shift-wise cash, card and wallet totals at day end.", "دن کے آخر میں شفٹ کے حساب سے کیش، کارڈ اور والٹ کا حساب۔")),
        ],
        "who_title": ("For every kind of food business.", "ہر قسم کے فوڈ بزنس کے لیے۔"),
        "who": [("Restaurants", "ریسٹورنٹس"), ("Cafés", "کیفے"), ("Fast food chains", "فاسٹ فوڈ چینز"), ("Cloud kitchens", "کلاؤڈ کچنز")],
        "kpis": [(("Orders today", "آج کے آرڈرز"), "318"), (("Sales today", "آج کی سیل"), "Rs 396,800"), (("Foodpanda", "فوڈ پانڈا"), "74")],
        "spark": [8, 12, 30, 52, 44, 26, 20, 34, 58, 72, 64, 40],
        "cols": [("Order", "آرڈر"), ("Type", "قسم"), ("Amount", "رقم"), ("Status", "اسٹیٹس")],
        "rows": [
            ("#2215", ("Dine-in T-7", "ڈائن اِن T-7"), "4,850", (WARN, "Cooking", "تیار ہو رہا ہے")),
            ("#2214", ("Foodpanda", "فوڈ پانڈا"), "2,390", (INFO, "Ready", "تیار")),
            ("#2213", ("Takeaway", "ٹیک اوے"), "1,640", (OK, "Served", "دے دیا گیا")),
            ("#2212", ("Delivery", "ڈیلیوری"), "3,120", (INFO, "On the way", "راستے میں")),
        ],
    },
    {
        "key": "edu", "slug": "eduflowerp", "name": "EduFlowERP",
        "tag": ("Schools & colleges", "اسکول اور کالج"),
        "title": ("Run your school without the paperwork.", "کاغذی کام کے بغیر اپنا اسکول چلائیں۔"),
        "lede": ("EduFlowERP handles admissions, fees, attendance, exams and results, and keeps parents updated through their own portal.",
                 "ایجو فلو ERP داخلے، فیس، حاضری، امتحانات اور نتائج سنبھالتا ہے، اور والدین کو ان کے اپنے پورٹل کے ذریعے باخبر رکھتا ہے۔"),
        "mods_title": ("The whole school year in one system.", "پورا تعلیمی سال ایک سسٹم میں۔"),
        "modules": [
            (("Admissions", "داخلے"), ("Online forms, student profiles and class allocation.", "آن لائن فارم، طلبہ کی پروفائل اور کلاس کی تقسیم۔")),
            (("Fees", "فیس"), ("Fee vouchers, discounts, fines and SMS reminders.", "فیس واؤچر، رعایت، جرمانے اور SMS یاد دہانیاں۔")),
            (("Attendance", "حاضری"), ("Daily attendance for students and staff.", "طلبہ اور اسٹاف کی روزانہ حاضری۔")),
            (("Exams & results", "امتحانات اور نتائج"), ("Marks entry, grading and printable report cards.", "نمبروں کا اندراج، گریڈنگ اور پرنٹ ہونے والے رزلٹ کارڈ۔")),
            (("Timetable", "ٹائم ٹیبل"), ("Class and teacher timetables without clashes.", "بغیر ٹکراؤ کے کلاس اور ٹیچر کا ٹائم ٹیبل۔")),
            (("Parent portal", "والدین کا پورٹل"), ("Parents see fees, attendance and results on their phone.", "والدین اپنے موبائل پر فیس، حاضری اور نتائج دیکھیں۔")),
        ],
        "who_title": ("For institutions of every size.", "ہر سائز کے تعلیمی ادارے کے لیے۔"),
        "who": [("Schools", "اسکول"), ("Colleges", "کالج"), ("Academies", "اکیڈمیز"), ("School systems", "اسکول سسٹمز")],
        "kpis": [(("Students", "طلبہ"), "1,240"), (("Present today", "آج حاضر"), "94%"), (("Fees collected", "وصول شدہ فیس"), "Rs 3.1M")],
        "spark": [20, 34, 48, 61, 70, 76, 79, 82, 85, 88, 90, 93],
        "cols": [("Student", "طالب علم"), ("Class", "کلاس"), ("Fee", "فیس"), ("Status", "اسٹیٹس")],
        "rows": [
            ("Ayesha Khan", "8-B", "6,500", (OK, "Paid", "ادا شدہ")),
            ("Ali Raza", "10-A", "7,200", (WARN, "Due", "باقی")),
            ("Fatima Noor", "5-C", "5,000", (OK, "Paid", "ادا شدہ")),
            ("Hamza Iqbal", "9-A", "7,000", (INFO, "Partial", "جزوی")),
        ],
    },
    {
        "key": "med", "slug": "medflowerp", "name": "MedFlowERP",
        "tag": ("Hospitals & clinics", "ہسپتال اور کلینک"),
        "title": ("Every patient, every department, one system.", "ہر مریض، ہر شعبہ، ایک سسٹم۔"),
        "lede": ("MedFlowERP connects reception, doctors, lab, pharmacy and billing, so a patient's full history is one click away.",
                 "میڈ فلو ERP ریسیپشن، ڈاکٹرز، لیب، فارمیسی اور بلنگ کو جوڑتا ہے، تاکہ مریض کی پوری ہسٹری ایک کلک پر ہو۔"),
        "mods_title": ("From the front desk to discharge.", "ریسیپشن سے ڈسچارج تک۔"),
        "modules": [
            (("OPD & tokens", "OPD اور ٹوکن"), ("Appointments, token queue and doctor schedules.", "اپوائنٹمنٹس، ٹوکن کی قطار اور ڈاکٹرز کا شیڈول۔")),
            (("Patient records", "مریض کا ریکارڈ"), ("History, prescriptions and visit notes in one file.", "ہسٹری، نسخے اور وزٹ نوٹس ایک فائل میں۔")),
            (("IPD", "داخلہ (IPD)"), ("Admissions, beds, wards and discharge summaries.", "داخلے، بیڈ، وارڈ اور ڈسچارج سمری۔")),
            (("Laboratory", "لیبارٹری"), ("Test orders, results entry and printed reports.", "ٹیسٹ آرڈر، نتائج کا اندراج اور پرنٹ رپورٹس۔")),
            (("Pharmacy", "فارمیسی"), ("Stock, expiry tracking and sales linked to prescriptions.", "اسٹاک، ایکسپائری کی نگرانی اور نسخے سے جڑی فروخت۔")),
            (("Billing", "بلنگ"), ("Consultation, lab, room and pharmacy charges on one bill.", "مشورہ، لیب، کمرہ اور فارمیسی کے چارجز ایک بل پر۔")),
        ],
        "who_title": ("For healthcare providers of every size.", "ہر سائز کے طبی اداروں کے لیے۔"),
        "who": [("Hospitals", "ہسپتال"), ("Clinics", "کلینک"), ("Diagnostic labs", "تشخیصی لیبز"), ("Pharmacies", "فارمیسیز")],
        "kpis": [(("OPD today", "آج کی OPD"), "186"), (("Beds in use", "زیرِ استعمال بیڈ"), "42 / 60"), (("Lab tests", "لیب ٹیسٹ"), "97")],
        "spark": [10, 28, 46, 58, 64, 52, 40, 48, 56, 50, 38, 30],
        "cols": [("Token", "ٹوکن"), ("Doctor", "ڈاکٹر"), ("Department", "شعبہ"), ("Status", "اسٹیٹس")],
        "rows": [
            ("T-031", "Dr. Sana Malik", ("Cardiology", "امراضِ قلب"), (WARN, "With doctor", "ڈاکٹر کے پاس")),
            ("T-032", "Dr. Usman Ali", ("General", "جنرل"), (INFO, "Waiting", "انتظار میں")),
            ("T-033", "Dr. Hina Shah", ("Paediatrics", "امراضِ اطفال"), (INFO, "Waiting", "انتظار میں")),
            ("T-030", "Dr. Sana Malik", ("Cardiology", "امراضِ قلب"), (OK, "Done", "مکمل")),
        ],
    },
]

CUSTOM = {
    "tag": ("Any idea, built for you", "آپ کا آئیڈیا، ہماری تیاری"),
    "title": ("Have an idea? We will build it.", "آئیڈیا ہے؟ ہم اسے بنائیں گے۔"),
    "lede": ("We turn your idea into a working web app, mobile app or AI tool, designed around how your business works.",
             "ہم آپ کے آئیڈیا کو کام کرتی ویب ایپ، موبائل ایپ یا AI ٹول میں بدلتے ہیں، آپ کے کاروبار کے انداز کے مطابق۔"),
    "flow": [
        ("idea", ("Your idea", "آپ کا آئیڈیا"), ("A few lines or a voice note is enough to start.", "شروع کرنے کے لیے چند لائنیں یا ایک وائس نوٹ کافی ہے۔")),
        ("design", ("Screens and plan", "اسکرینز اور پلان"), ("You see and approve the design first.", "پہلے آپ ڈیزائن دیکھ کر منظور کرتے ہیں۔")),
        ("rocket", ("Working product", "مکمل پروڈکٹ"), ("Live on the web, Android or iOS.", "ویب، اینڈرائیڈ یا iOS پر لائیو۔")),
    ],
    "services": [
        (("Web applications", "ویب ایپلیکیشنز"), ("Portals, dashboards and online systems that run in any browser.", "پورٹل، ڈیش بورڈ اور آن لائن سسٹم جو ہر براؤزر میں چلیں۔")),
        (("Mobile apps", "موبائل ایپس"), ("Android and iOS apps for your customers or your staff.", "آپ کے کسٹمرز یا اسٹاف کے لیے اینڈرائیڈ اور iOS ایپس۔")),
        (("AI tools & chatbots", "AI ٹولز اور چیٹ بوٹس"), ("Assistants that answer customers, read documents or automate work.", "ایسے اسسٹنٹ جو کسٹمرز کو جواب دیں، دستاویزات پڑھیں یا کام خودکار کریں۔")),
        (("E-commerce", "ای کامرس"), ("Online stores with payments, delivery and inventory.", "پیمنٹ، ڈیلیوری اور انوینٹری کے ساتھ آن لائن اسٹور۔")),
        (("Integrations", "انٹیگریشنز"), ("Connect your software with banks, couriers, FBR or other systems.", "اپنے سافٹ ویئر کو بینکوں، کوریئر، FBR یا دوسرے سسٹمز سے جوڑیں۔")),
        (("Games", "گیمز"), ("Mobile and web games, from idea to the app store.", "موبائل اور ویب گیمز، آئیڈیا سے ایپ اسٹور تک۔")),
    ],
    "budgets": [("Under Rs 200,000", "2 لاکھ روپے سے کم"), ("Rs 200,000 to 500,000", "2 سے 5 لاکھ روپے"),
                ("Rs 500,000 to 1,500,000", "5 سے 15 لاکھ روپے"), ("Above Rs 1,500,000", "15 لاکھ روپے سے زیادہ"),
                ("Not sure yet", "ابھی معلوم نہیں")],
    "timelines": [("Within 1 month", "ایک مہینے میں"), ("1 to 3 months", "1 سے 3 مہینے"),
                  ("3 to 6 months", "3 سے 6 مہینے"), ("No fixed date", "کوئی مقررہ تاریخ نہیں")],
}

GAMES = [
    {
        "key": "game1", "slug": "cyber-coins-adventure", "name": "Cyber Coins Adventure",
        "genre": ("Adventure · Coin collecting", "ایڈونچر · سکے جمع کریں"),
        "title": ("Run, dodge, collect.", "دوڑیں، بچیں، جمع کریں۔"),
        "lede": ("Race through a neon city, dodge security drones and collect cyber coins to unlock new districts.",
                 "نیون شہر میں دوڑیں، سیکیورٹی ڈرونز سے بچیں اور سائبر سکے جمع کر کے نئے علاقے کھولیں۔"),
        "platforms": ["ANDROID", "iOS", "WEB"],
        "feat_title": ("A city full of coins and traps.", "سکوں اور جالوں سے بھرا شہر۔"),
        "features": [
            (("Neon city levels", "نیون شہر کے لیولز"), ("Each district has its own traps, drones and secret routes.", "ہر علاقے کے اپنے جال، ڈرونز اور خفیہ راستے۔")),
            (("Coins & upgrades", "سکے اور اپگریڈز"), ("Spend cyber coins on speed boosts, shields and new outfits.", "سائبر سکوں سے اسپیڈ بوسٹ، شیلڈ اور نئے لباس خریدیں۔")),
            (("Daily challenges", "روزانہ چیلنجز"), ("New missions every day with bonus rewards.", "ہر روز نئے مشن اور اضافی انعامات۔")),
            (("Leaderboards", "لیڈر بورڈ"), ("Compete with friends for the highest coin score.", "سب سے زیادہ سکوں کے لیے دوستوں سے مقابلہ کریں۔")),
            (("Boss chases", "باس کا پیچھا"), ("Escape giant security bots at the end of each district.", "ہر علاقے کے آخر میں بڑے سیکیورٹی روبوٹس سے بچ نکلیں۔")),
            (("Play anywhere", "کہیں بھی کھیلیں"), ("Your progress follows you across phone and web.", "آپ کی پیش رفت موبائل اور ویب دونوں پر ساتھ رہتی ہے۔")),
        ],
    },
    {
        "key": "game2", "slug": "bat-force-strikes", "name": "Bat Force Strikes",
        "genre": ("Action · Tactical shooter", "ایکشن · ٹیکٹیکل شوٹر"),
        "title": ("Strike fast. Strike at night.", "تیز وار، رات کا وار۔"),
        "lede": ("Lead the Bat Force squad on fast night missions. Aim, take cover and clear every level.",
                 "بیٹ فورس دستے کو رات کے تیز رفتار مشنز پر لے جائیں۔ نشانہ لیں، آڑ لیں اور ہر لیول جیتیں۔"),
        "platforms": ["ANDROID", "iOS", "PC"],
        "feat_title": ("Tactics, teamwork and night ops.", "حکمتِ عملی، ٹیم ورک اور رات کے آپریشن۔"),
        "features": [
            (("Night missions", "رات کے مشنز"), ("Stealth and assault missions across a city after dark.", "اندھیرے میں شہر بھر میں خفیہ اور حملہ آور مشنز۔")),
            (("Squad control", "دستے کا کنٹرول"), ("Give orders to your team and plan every move.", "اپنی ٹیم کو حکم دیں اور ہر چال کی منصوبہ بندی کریں۔")),
            (("Weapons & gear", "ہتھیار اور سامان"), ("Unlock and upgrade weapons, armour and gadgets.", "ہتھیار، زرہ اور گیجٹس کھولیں اور اپگریڈ کریں۔")),
            (("Team mode", "ٹیم موڈ"), ("Team up with friends online.", "دوستوں کے ساتھ آن لائن ٹیم بنائیں۔")),
            (("Ranks & medals", "رینک اور میڈلز"), ("Earn medals and climb from recruit to commander.", "میڈل جیتیں اور ریکروٹ سے کمانڈر تک ترقی کریں۔")),
            (("Smooth controls", "آسان کنٹرولز"), ("Touch controls on mobile, keyboard and mouse on PC.", "موبائل پر ٹچ، اور PC پر کی بورڈ اور ماؤس۔")),
        ],
    },
]

ALL_PRODUCT_NAMES = [p["name"] for p in PRODUCTS] + ["Custom Software"] + [g["name"] for g in GAMES]
