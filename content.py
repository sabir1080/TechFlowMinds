"""Site content for TechFlow Minds. Every string is an (English, Urdu) pair.

Screenshots: put image files in assets/screens/<slug>/ and list them in "shots" as
("file.webp", ("English caption", "Urdu caption")). An empty list shows placeholders.
Video: set "video" to {"file": "assets/video/<slug>.mp4"} (optionally "poster") or
{"youtube": "<video id>"}. None shows a "video coming soon" placeholder.

Edit text here, then run `python3 build.py`. Product features are taken from each product's own repository (see the source comments).
Screenshots are real; the RestaurantERP dashboard preview uses sample data and says so.
"""

COMMON_UR = {
    "nav.products": "پروڈکٹس", "nav.games": "گیمز", "nav.custom": "کسٹم سافٹ ویئر",
    "nav.why": "ہم کیوں", "nav.contact": "رابطہ", "nav.demo": "ڈیمو بک کریں",
    "hero.cta1": "مفت ڈیمو بک کریں", "p5.cta": "اپنا آئیڈیا بتائیں",
    "f.send": "واٹس ایپ پر بھیجیں",
    "f.note": "آپ کا پیغام واٹس ایپ میں کھل گیا ہے۔ وہاں بھیجیں دبائیں، ہم جلد جواب دیں گے۔",
    "f.err": "براہِ کرم اپنا نام اور فون نمبر لکھیں۔",
    "c.email": "ای میل", "c.wa": "واٹس ایپ", "c.call": "کال کریں", "c.chat": "واٹس ایپ پر بات کریں", "c.copy": "ای میل ایڈریس کاپی کریں", "c.copied": "کاپی ہو گیا",
    "demo.btn": "لائیو ڈیمو کھولیں",
    "demo.note": "مفت سرور پر ہے: پہلی بار کھلنے میں ایک منٹ لگ سکتا ہے۔",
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

# Public contact details, from the TradeFlowERP configuration defaults and the TradeFlow website.
CONTACT = {"email": "techflowminds@gmail.com", "whatsapp": "+92 345 3231545", "wa_link": "https://wa.me/923453231545"}

PRODUCTS = [
    # Source: sabir1080/tradeflow-erp-saas README (features implemented in code) and the
    # screenshots from sabir1080/TradeFlow-website.
    {
        "key": "trade", "video": None,
        # Render service "tradeflow_demo"; its README keeps the login private.
        "demo": {"url": "https://tradeflow-demo.onrender.com/",
                 "login": ("Ask us on WhatsApp for a demo login.", "ڈیمو لاگ اِن کے لیے واٹس ایپ پر رابطہ کریں۔"),
                 "login_on_whatsapp": True}, "slug": "tradeflowerp", "name": "TradeFlowERP", "status": "live",
        "tag": ("Retail & trading", "ریٹیل اور تجارت"),
        "title": ("Stock, sales and accounts, posted to one ledger.", "اسٹاک، سیل اور اکاؤنٹس، سب ایک ہی لیجر میں۔"),
        "lede": ("TradeFlowERP runs inventory across warehouses, a counter POS, purchasing, customers and suppliers, and full double-entry accounting. Every posted document writes a journal entry, so your financial statements always match your stock and sales.",
                 "ٹریڈ فلو ERP کئی گوداموں کی انوینٹری، کاؤنٹر POS، خریداری، کسٹمرز اور سپلائرز، اور مکمل ڈبل انٹری اکاؤنٹنگ چلاتا ہے۔ ہر پوسٹ شدہ دستاویز جرنل انٹری بناتی ہے، اس لیے آپ کے مالی گوشوارے ہمیشہ اسٹاک اور سیل سے میل کھاتے ہیں۔"),
        "mods_title": ("Everything in the current release.", "موجودہ ورژن کی تمام سہولیات۔"),
        "modules": [
            (("Multi-warehouse inventory", "کئی گوداموں کی انوینٹری"), ("Items with SKU, barcode and alternate units, decimal quantities, reorder levels with low-stock email, transfers between warehouses, and weighted-average stock valuation.", "SKU، بارکوڈ اور متبادل یونٹس والے آئٹمز، اعشاریہ مقدار، ری آرڈر لیول اور کم اسٹاک ای میل، گوداموں کے درمیان ٹرانسفر، اور ویٹڈ ایوریج اسٹاک ویلیوایشن۔")),
            (("Physical stock count", "اسٹاک کی گنتی"), ("Count, approve and post in steps. The approver must be a different admin from the person who counted.", "گنتی، منظوری اور پوسٹنگ مرحلہ وار۔ منظوری دینے والا ایڈمن گنتی کرنے والے سے مختلف ہونا ضروری ہے۔")),
            (("Batches and expiry", "بیچ اور ایکسپائری"), ("Batch number and expiry on purchases. Sales take stock from the batch that expires first and skip expired batches.", "خریداری پر بیچ نمبر اور ایکسپائری۔ فروخت میں پہلے ختم ہونے والا بیچ استعمال ہوتا ہے اور ایکسپائر شدہ بیچ چھوڑ دیے جاتے ہیں۔")),
            (("Business categories", "کاروباری کیٹیگریز"), ("Grocery, pharmacy, garments, footwear, electronics and hardware, with fields such as size, colour, brand, fabric and season.", "گروسری، فارمیسی، گارمنٹس، فٹ ویئر، الیکٹرانکس اور ہارڈویئر، سائز، رنگ، برانڈ، فیبرک اور سیزن جیسی فیلڈز کے ساتھ۔")),
            (("Sales and POS", "سیل اور POS"), ("Draft and posted sales, returns, quotations and delivery challans. The POS has barcode lookup, held bills, walk-in customers and 80 mm receipts.", "ڈرافٹ اور پوسٹ شدہ سیل، ریٹرن، کوٹیشن اور ڈیلیوری چالان۔ POS میں بارکوڈ تلاش، ہولڈ بلز، واک اِن کسٹمر اور 80 ملی میٹر رسید۔")),
            (("Salesmen", "سیلزمین"), ("Pick a salesman on each sale. Field salesmen see only their own documents, and a report shows net sales and outstanding per salesman.", "ہر سیل پر سیلزمین منتخب کریں۔ فیلڈ سیلزمین صرف اپنی دستاویزات دیکھتے ہیں، اور رپورٹ ہر سیلزمین کی نیٹ سیل اور بقایا دکھاتی ہے۔")),
            (("Purchasing", "خریداری"), ("Purchase orders, purchases, purchase returns, single and bulk supplier payments, and supplier ledgers with exports.", "پرچیز آرڈر، خریداری، پرچیز ریٹرن، ایک یا کئی سپلائرز کو ادائیگی، اور ایکسپورٹ کے ساتھ سپلائر لیجر۔")),
            (("Double-entry accounting", "ڈبل انٹری اکاؤنٹنگ"), ("Chart of accounts, journal entries with reversal, fiscal years and periods, year-end close, tax codes, and cash and bank accounts.", "چارٹ آف اکاؤنٹس، ریورسل کے ساتھ جرنل انٹریز، مالی سال اور پیریڈز، سال کے آخر کی کلوزنگ، ٹیکس کوڈز، اور کیش اور بینک اکاؤنٹس۔")),
            (("Financial reports", "مالیاتی رپورٹس"), ("Balance sheet, profit and loss, trial balance, cash flow, stock valuation, receivable and payable ageing, cash book and tax summary.", "بیلنس شیٹ، نفع و نقصان، ٹرائل بیلنس، کیش فلو، اسٹاک ویلیوایشن، وصولی اور ادائیگی کی ایجنگ، کیش بک اور ٹیکس سمری۔")),
            (("Fixed assets", "فکسڈ اثاثے"), ("Asset register with monthly depreciation and disposal, posted to the ledger.", "ماہانہ فرسودگی اور ڈسپوزل کے ساتھ اثاثوں کا رجسٹر، لیجر میں پوسٹ۔")),
            (("HR and payroll", "HR اور پے رول"), ("Optional modules: employees, attendance, leave, payroll, payslips and advances, with a self-service menu for staff.", "اختیاری ماڈیولز: ملازمین، حاضری، چھٹیاں، پے رول، پے سلپس اور ایڈوانس، اسٹاف کے لیے سیلف سروس مینیو کے ساتھ۔")),
            (("Users and security", "یوزرز اور سیکیورٹی"), ("Staff, manager and admin roles, warehouse-level access, email-verified accounts, audit log, and backup and restore.", "اسٹاف، مینیجر اور ایڈمن رولز، گودام کی سطح پر رسائی، ای میل سے تصدیق شدہ اکاؤنٹس، آڈٹ لاگ، اور بیک اپ اور ریسٹور۔")),
            (("Several businesses", "کئی کاروبار"), ("One installation can serve several businesses, each with its own data, users, fiscal year and currency.", "ایک انسٹالیشن کئی کاروبار چلا سکتی ہے، ہر ایک کا اپنا ڈیٹا، یوزرز، مالی سال اور کرنسی۔")),
            (("Labels and import", "لیبل اور امپورٹ"), ("Print Code128 barcode or QR labels, and import items, customers and suppliers from CSV, Excel or JSON.", "Code128 بارکوڈ یا QR لیبل پرنٹ کریں، اور آئٹمز، کسٹمرز اور سپلائرز CSV، ایکسل یا JSON سے امپورٹ کریں۔")),
            (("User manual", "یوزر مینوئل"), ("A built-in manual with 25 sections in English and Roman Urdu.", "انگریزی اور رومن اردو میں 25 حصوں پر مشتمل بلٹ اِن مینوئل۔")),
        ],
        "who_title": ("Made for shops and trading businesses.", "دکانوں اور تجارتی کاروبار کے لیے۔"),
        "who": [("Departmental stores", "ڈیپارٹمنٹل اسٹورز"), ("Pharmacies", "فارمیسیز"), ("Grocery & FMCG", "گروسری اور FMCG"),
                ("Garments & footwear", "گارمنٹس اور فٹ ویئر"), ("Electronics", "الیکٹرانکس"), ("Hardware", "ہارڈویئر"), ("Distributors", "ڈسٹری بیوٹرز")],
        "shots_kind": "desktop",
        "shots": [
            ("screen-02.webp", ("Business dashboard", "بزنس ڈیش بورڈ")),
            ("screen-06.webp", ("Point of sale", "پوائنٹ آف سیل")),
            ("screen-04.webp", ("Items", "آئٹمز")),
            ("screen-05.webp", ("Item ledger", "آئٹم لیجر")),
            ("screen-13.webp", ("Sales invoice", "سیل انوائس")),
            ("screen-17.webp", ("Profit and loss", "نفع و نقصان")),
            ("screen-18.webp", ("Balance sheet", "بیلنس شیٹ")),
            ("screen-21.webp", ("Accounts ageing", "اکاؤنٹس ایجنگ")),
            ("screen-31.webp", ("Fixed asset register", "فکسڈ اثاثہ رجسٹر")),
            ("screen-35.webp", ("User management", "یوزر مینجمنٹ")),
            ("screen-38.webp", ("Audit log", "آڈٹ لاگ")),
            ("screen-41.webp", ("User manual", "یوزر مینوئل")),
        ],
    },
    # Source: sabir1080/RestaurantERP README phases 1-10 (all marked done) and docs/USER_GUIDE.md.
    {
        "key": "rest", "video": None, "slug": "restauranterp", "name": "RestaurantERP", "status": "live",
        "tag": ("Restaurants & food businesses", "ریسٹورنٹ اور فوڈ بزنس"),
        "title": ("From order to kitchen to cash, in one flow.", "آرڈر سے کچن اور کیش تک، سب ایک ہی بہاؤ میں۔"),
        "lede": ("RestaurantERP is built for Pakistani restaurants: a fast POS, kitchen screens, recipe-based stock, delivery riders, live Foodpanda orders, FBR invoice registration and automatic accounts, for one branch or many. Screens work in English and Urdu.",
                 "ریسٹورنٹ ERP پاکستانی ریسٹورنٹس کے لیے بنا ہے: تیز POS، کچن اسکرینز، ریسیپی پر مبنی اسٹاک، ڈیلیوری رائیڈرز، لائیو فوڈ پانڈا آرڈرز، FBR انوائس رجسٹریشن اور خودکار اکاؤنٹس، ایک برانچ ہو یا کئی۔ اسکرینز انگریزی اور اردو دونوں میں ہیں۔"),
        "mods_title": ("Fifteen modules, all in the current release.", "پندرہ ماڈیولز، سب موجودہ ورژن میں۔"),
        "modules": [
            (("POS", "POS"), ("Dine-in, takeaway, delivery, drive-thru and pre-orders, a table map, split bills, several payment methods, refunds, and discounts that need a manager PIN.", "ڈائن اِن، ٹیک اوے، ڈیلیوری، ڈرائیو تھرو اور پری آرڈر، ٹیبل میپ، بل تقسیم، کئی ادائیگی کے طریقے، ریفنڈ، اور مینیجر PIN سے ڈسکاؤنٹ۔")),
            (("Menu", "مینیو"), ("Variants, options, deals and special prices.", "ویریئنٹس، آپشنز، ڈیلز اور خاص قیمتیں۔")),
            (("Kitchen display", "کچن ڈسپلے"), ("KOTs go to the right station, with an expo screen, live order status and food-ready alerts.", "KOT صحیح اسٹیشن پر جاتا ہے، ایکسپو اسکرین، لائیو آرڈر اسٹیٹس اور کھانا تیار ہونے کے الرٹ کے ساتھ۔")),
            (("Keeps working offline", "انٹرنیٹ کے بغیر بھی"), ("When the internet drops, actions wait in a queue and are sent safely once it is back.", "انٹرنیٹ جانے پر کام قطار میں رہتے ہیں اور واپس آتے ہی محفوظ طریقے سے بھیج دیے جاتے ہیں۔")),
            (("Inventory and recipes", "انوینٹری اور ریسیپی"), ("Recipes for sizes, options and deals deduct stock on payment. Transfers, wastage, counts, production, expiry, low stock and food cost percentage.", "سائز، آپشنز اور ڈیلز کی ریسیپی ادائیگی پر اسٹاک کم کرتی ہے۔ ٹرانسفر، ضیاع، گنتی، پروڈکشن، ایکسپائری، کم اسٹاک اور فوڈ کاسٹ فیصد۔")),
            (("Purchasing", "خریداری"), ("Vendors, purchase orders, goods received with landed cost, returns, vendor khata and payables ageing.", "وینڈرز، پرچیز آرڈر، لینڈڈ کاسٹ کے ساتھ مال کی وصولی، واپسی، وینڈر کھاتہ اور واجبات کی ایجنگ۔")),
            (("Customers and loyalty", "کسٹمرز اور لائلٹی"), ("Customer khata with credit limits, loyalty points and feedback.", "کریڈٹ حد کے ساتھ کسٹمر کھاتہ، لائلٹی پوائنٹس اور فیڈبیک۔")),
            (("Delivery", "ڈیلیوری"), ("Delivery zones, riders with their own app, and rider cash settlement.", "ڈیلیوری زونز، اپنی ایپ کے ساتھ رائیڈرز، اور رائیڈر کیش سیٹلمنٹ۔")),
            (("Foodpanda and other apps", "فوڈ پانڈا اور دوسری ایپس"), ("Live or manual mode: accept or reject orders, sync status automatically, and see a commission report.", "لائیو یا مینوئل موڈ: آرڈر قبول یا رد کریں، اسٹیٹس خود بخود اپڈیٹ ہو، اور کمیشن رپورٹ دیکھیں۔")),
            (("Accounting", "اکاؤنٹنگ"), ("Balanced journals for every operation, expenses, petty cash, profit and loss, trial balance and branch comparison.", "ہر کام کی متوازن جرنل انٹری، اخراجات، پیٹی کیش، نفع و نقصان، ٹرائل بیلنس اور برانچوں کا موازنہ۔")),
            (("Tax and FBR", "ٹیکس اور FBR"), ("Provincial tax rates and FBR or provincial invoice registration, with the fiscal number and QR code on receipts.", "صوبائی ٹیکس ریٹس اور FBR یا صوبائی انوائس رجسٹریشن، رسید پر فسکل نمبر اور QR کوڈ کے ساتھ۔")),
            (("Staff and payroll", "اسٹاف اور پے رول"), ("PIN clock-in with late and overtime, advances, bonus and fines, service-charge sharing and printable payslips.", "دیر اور اوور ٹائم کے ساتھ PIN حاضری، ایڈوانس، بونس اور جرمانے، سروس چارج کی تقسیم اور پرنٹ ہونے والی پے سلپس۔")),
            (("Reservations, buffet and banquets", "ریزرویشن، بوفے اور بینکوئٹ"), ("Bookings without double booking, per-head buffet prices for adults and children, and banquet and deg orders with advances and hall clash warnings.", "ڈبل بکنگ کے بغیر ریزرویشن، بڑوں اور بچوں کے لیے فی کس بوفے قیمت، اور ایڈوانس اور ہال ٹکراؤ کی وارننگ کے ساتھ بینکوئٹ اور دیگ آرڈرز۔")),
            (("Dashboard and 19 reports", "ڈیش بورڈ اور 19 رپورٹس"), ("A live owner dashboard and reports such as daily sales, busy hours, food cost and branch comparison, in Excel, CSV or PDF, plus scheduled email reports.", "لائیو اونر ڈیش بورڈ اور روزانہ سیل، رش کے اوقات، فوڈ کاسٹ اور برانچ موازنہ جیسی رپورٹس، ایکسل، CSV یا PDF میں، اور شیڈول شدہ ای میل رپورٹس۔")),
            (("Security and backups", "سیکیورٹی اور بیک اپ"), ("Roles with PIN login, an audit log, data separation between restaurants, nightly verified backups and an installable phone app.", "PIN لاگ اِن کے ساتھ رولز، آڈٹ لاگ، ریسٹورنٹس کے ڈیٹا کی علیحدگی، رات کو تصدیق شدہ بیک اپ اور فون پر انسٹال ہونے والی ایپ۔")),
        ],
        "who_title": ("For every kind of food business.", "ہر قسم کے فوڈ بزنس کے لیے۔"),
        "who": [("Family dine-in", "فیملی ڈائن اِن"), ("Fast food", "فاسٹ فوڈ"), ("BBQ & karahi", "BBQ اور کڑاہی"), ("Dhaba", "ڈھابہ"),
                ("Café & bakery", "کیفے اور بیکری"), ("Cloud kitchen", "کلاؤڈ کچن"), ("Buffet & banquet", "بوفے اور بینکوئٹ")],
        "shots_kind": "desktop",
        # Captured from RestaurantERP running locally with its seed_demo data (demo restaurant, sample figures).
        "shots": [
            ("busy-hours.webp", ("Busy hours heat map", "رش کے اوقات کا ہیٹ میپ")),
            ("pos.webp", ("POS with the table map", "ٹیبل میپ کے ساتھ POS")),
            ("menu.webp", ("Menu with deals and prices", "ڈیلز اور قیمتوں کے ساتھ مینیو")),
            ("inventory.webp", ("Inventory and expiry", "انوینٹری اور ایکسپائری")),
            ("daily-sales.webp", ("Daily sales report", "روزانہ سیل رپورٹ")),
            ("item-sales.webp", ("Item sales report", "آئٹم سیل رپورٹ")),
            ("food-cost.webp", ("Food cost vs sales", "فوڈ کاسٹ بمقابلہ سیل")),
            ("payment-methods.webp", ("Payment methods", "ادائیگی کے طریقے")),
            ("accounting.webp", ("Accounts overview", "اکاؤنٹس کا جائزہ")),
            ("purchasing.webp", ("Vendor payables", "وینڈر واجبات")),
            ("banquet-deg-orders.webp", ("Banquet and deg orders", "بینکوئٹ اور دیگ آرڈرز")),
            ("staff-payroll.webp", ("Staff and payroll", "اسٹاف اور پے رول")),
        ],
        "kpis": [(("Orders today", "آج کے آرڈرز"), "318"), (("Sales today", "آج کی سیل"), "Rs 396,800"), (("Food cost", "فوڈ کاسٹ"), "31%")],
        "spark": [8, 12, 30, 52, 44, 26, 20, 34, 58, 72, 64, 40],
        "cols": [("Order", "آرڈر"), ("Type", "قسم"), ("Amount", "رقم"), ("Status", "اسٹیٹس")],
        "rows": [
            ("#2215", ("Dine-in T-7", "ڈائن اِن T-7"), "4,850", ("warn", "In kitchen", "کچن میں")),
            ("#2214", ("Foodpanda", "فوڈ پانڈا"), "2,390", ("info", "Ready", "تیار")),
            ("#2213", ("Takeaway", "ٹیک اوے"), "1,640", ("ok", "Paid", "ادا شدہ")),
            ("#2212", ("Delivery", "ڈیلیوری"), "3,120", ("info", "With rider", "رائیڈر کے پاس")),
        ],
    },
    # Source: sabir1080/SchoolMS README (roadmap items marked done) and its manual screenshots.
    {
        "key": "edu", "video": None,
        # Render static site "schoolms-web"; demo institute from SchoolMS seed_demo.
        "demo": {"url": "https://schoolms-web-vzpe.onrender.com/login/?code=demo",
                 "login": ("Demo login: institute code demo, username admin, password demo1234.",
                           "ڈیمو لاگ اِن: انسٹی ٹیوٹ کوڈ demo، یوزر نیم admin، پاس ورڈ demo1234۔")}, "slug": "eduflowerp", "name": "EduFlowERP", "status": "live",
        "tag": ("Schools, colleges & academies", "اسکول، کالج اور اکیڈمیز"),
        "title": ("Run your institute from any phone or laptop.", "اپنا ادارہ کسی بھی فون یا لیپ ٹاپ سے چلائیں۔"),
        "lede": ("EduFlowERP covers admissions, attendance, fees with online payment, exams and report cards, timetables, homework and staff salaries. Parents and students get their own portal, and alerts reach parents by SMS, WhatsApp or app notification.",
                 "ایجو فلو ERP داخلے، حاضری، آن لائن ادائیگی کے ساتھ فیس، امتحانات اور رزلٹ کارڈ، ٹائم ٹیبل، ہوم ورک اور اسٹاف کی تنخواہیں سنبھالتا ہے۔ والدین اور طلبہ کا اپنا پورٹل ہے، اور الرٹس SMS، واٹس ایپ یا ایپ نوٹیفکیشن سے والدین تک پہنچتے ہیں۔"),
        "mods_title": ("The whole school year in one system.", "پورا تعلیمی سال ایک سسٹم میں۔"),
        "modules": [
            (("Admissions and students", "داخلے اور طلبہ"), ("An online admission form you share as a link, automatic admission numbers, and guardians shared by siblings.", "لنک کے ذریعے آن لائن داخلہ فارم، خودکار داخلہ نمبر، اور بہن بھائیوں کے مشترکہ سرپرست۔")),
            (("Attendance", "حاضری"), ("Daily attendance per section (present, absent, leave, late), monthly reports and low-attendance warnings.", "ہر سیکشن کی روزانہ حاضری (حاضر، غیر حاضر، چھٹی، دیر)، ماہانہ رپورٹس اور کم حاضری کی وارننگ۔")),
            (("Fees", "فیس"), ("Monthly and once-a-session fees, student discounts, bills for the whole institute in one step, partial payments and printable receipts.", "ماہانہ اور سالانہ فیس، طلبہ کی رعایت، پورے ادارے کے بل ایک قدم میں، جزوی ادائیگی اور پرنٹ ہونے والی رسیدیں۔")),
            (("Online fee payment", "آن لائن فیس ادائیگی"), ("Parents pay through JazzCash, Easypaisa, Safepay or Stripe, using the institute's own merchant account.", "والدین ادارے کے اپنے مرچنٹ اکاؤنٹ کے ذریعے جاز کیش، ایزی پیسہ، سیف پے یا اسٹرائپ سے ادائیگی کرتے ہیں۔")),
            (("Exams and results", "امتحانات اور نتائج"), ("Date sheets, marks entry by teachers, a grading scale, positions, A4 report cards and a weighted annual result.", "ڈیٹ شیٹ، اساتذہ کی جانب سے نمبروں کا اندراج، گریڈنگ اسکیل، پوزیشنز، A4 رزلٹ کارڈ اور ویٹڈ سالانہ نتیجہ۔")),
            (("Timetable", "ٹائم ٹیبل"), ("Bell schedule, class and teacher timetables, and a check that no teacher is in two classes at once.", "گھنٹیوں کا شیڈول، کلاس اور ٹیچر کا ٹائم ٹیبل، اور یہ چیک کہ کوئی ٹیچر ایک وقت میں دو کلاسوں میں نہ ہو۔")),
            (("Homework and diary", "ہوم ورک اور ڈائری"), ("Teachers write the daily diary; parents and students see what is due.", "اساتذہ روزانہ ڈائری لکھتے ہیں؛ والدین اور طلبہ باقی کام دیکھتے ہیں۔")),
            (("Messages to parents", "والدین کو پیغامات"), ("Absent alerts, results, fee reminders and notices by SMS or WhatsApp, plus notifications on the parents' phones.", "غیر حاضری، نتائج، فیس کی یاد دہانی اور نوٹس SMS یا واٹس ایپ سے، اور والدین کے فون پر نوٹیفکیشن۔")),
            (("Staff and payroll", "اسٹاف اور پے رول"), ("Staff records, monthly salary slips in one tap, bonus and deductions, and payment by cash, bank, JazzCash or Easypaisa.", "اسٹاف ریکارڈ، ایک ٹیپ میں ماہانہ سیلری سلپ، بونس اور کٹوتیاں، اور کیش، بینک، جاز کیش یا ایزی پیسہ سے ادائیگی۔")),
            (("Promotion and certificates", "پروموشن اور سرٹیفکیٹس"), ("Promote students using their results, and print character, school leaving and bonafide certificates.", "نتائج کی بنیاد پر طلبہ کو اگلی کلاس میں بھیجیں، اور کیریکٹر، اسکول لیونگ اور بونافائیڈ سرٹیفکیٹ پرنٹ کریں۔")),
            (("ID cards", "ID کارڈز"), ("Card-size student ID cards with photo, logo and QR code, for one student or a whole section.", "تصویر، لوگو اور QR کوڈ کے ساتھ کارڈ سائز اسٹوڈنٹ ID، ایک طالب علم یا پورے سیکشن کے لیے۔")),
            (("Reports", "رپورٹس"), ("Student list, attendance, fee dues and collection, result sheets and salaries, in Excel or PDF.", "طلبہ کی فہرست، حاضری، فیس کے بقایا جات اور وصولی، رزلٹ شیٹس اور تنخواہیں، ایکسل یا PDF میں۔")),
            (("Parent and student portals", "والدین اور طلبہ کے پورٹل"), ("Parents see each child's attendance, bills, results, timetable and homework. Installs on the phone like an app.", "والدین ہر بچے کی حاضری، بل، نتائج، ٹائم ٹیبل اور ہوم ورک دیکھتے ہیں۔ فون پر ایپ کی طرح انسٹال ہوتا ہے۔")),
            (("Your logo and colours", "آپ کا لوگو اور رنگ"), ("Your institute's logo and theme colour on the login page, report cards, certificates and slips.", "لاگ اِن پیج، رزلٹ کارڈز، سرٹیفکیٹس اور سلپس پر آپ کے ادارے کا لوگو اور رنگ۔")),
            (("Backups and recycle bin", "بیک اپ اور ری سائیکل بن"), ("Daily automatic backups, a download in Excel, and deleted records you can restore for 30 days.", "روزانہ خودکار بیک اپ، ایکسل میں ڈاؤن لوڈ، اور ڈیلیٹ شدہ ریکارڈ 30 دن تک واپس لانے کی سہولت۔")),
        ],
        "who_title": ("For institutes of every kind.", "ہر قسم کے تعلیمی ادارے کے لیے۔"),
        "who": [("Schools", "اسکول"), ("Colleges", "کالج"), ("Universities", "یونیورسٹیز"), ("Coaching centres", "کوچنگ سینٹرز"), ("Tuition centres", "ٹیوشن سینٹرز")],
        "shots_kind": "phone",
        "shots": [
            ("first-setup-dashboard.webp", ("Dashboard", "ڈیش بورڈ")),
            ("students.webp", ("Students", "طلبہ")),
            ("attendance.webp", ("Attendance", "حاضری")),
            ("fees.webp", ("Fees", "فیس")),
            ("online-pay.webp", ("Online fee payment", "آن لائن فیس ادائیگی")),
            ("exams.webp", ("Exams and results", "امتحانات اور نتائج")),
            ("timetable.webp", ("Timetable", "ٹائم ٹیبل")),
            ("messages.webp", ("Messages to parents", "والدین کو پیغامات")),
            ("online-admission.webp", ("Online admission", "آن لائن داخلہ")),
            ("reports.webp", ("Reports", "رپورٹس")),
        ],
    },
    # Source: sabir1080/MedFlowERP README ("What's inside") and its seed demo hospital; screenshots
    # captured from MedFlowERP running locally with that demo data plus sample patients, tokens and bills.
    {
        "key": "med", "video": None,
        # Render services "medflowerp-web" / "medflowerp-api"; demo hospital from the seed.
        "demo": {"url": "https://medflowerp-web.onrender.com/login",
                 "login": ("Ask us on WhatsApp for a demo login.", "ڈیمو لاگ اِن کے لیے واٹس ایپ پر رابطہ کریں۔"),
                 "login_on_whatsapp": True}, "slug": "medflowerp", "name": "MedFlowERP", "status": "live",
        "tag": ("Hospitals & clinics", "ہسپتال اور کلینک"),
        "title": ("Reception to discharge, in one hospital system.", "ریسیپشن سے ڈسچارج تک، ایک ہی ہسپتال سسٹم میں۔"),
        "lede": ("MedFlowERP runs reception, OPD, pharmacy, laboratory, wards, operation theatre, billing, panels and Sehat Card, accounts, HR and payroll for Pakistani hospitals and clinics. It keeps working when the internet drops, and every screen is in English and Urdu.",
                 "میڈ فلو ERP پاکستانی ہسپتالوں اور کلینکس کے لیے ریسیپشن، OPD، فارمیسی، لیبارٹری، وارڈز، آپریشن تھیٹر، بلنگ، پینل اور صحت کارڈ، اکاؤنٹس، HR اور پے رول چلاتا ہے۔ انٹرنیٹ جانے پر بھی کام جاری رہتا ہے، اور ہر اسکرین انگریزی اور اردو دونوں میں ہے۔"),
        "mods_title": ("Every department of the hospital, in the current release.", "ہسپتال کا ہر شعبہ، موجودہ ورژن میں۔"),
        "modules": [
            (("Patients and reception", "مریض اور ریسیپشن"), ("MR numbers, CNIC and phone checks, duplicate detection, Urdu names, panel, Sehat Card and Zakat categories, and a patient card with QR code.", "MR نمبر، شناختی کارڈ اور فون کی جانچ، ڈپلیکیٹ کی نشاندہی، اردو نام، پینل، صحت کارڈ اور زکوٰۃ کیٹیگریز، اور QR کوڈ والا مریض کارڈ۔")),
            (("Appointments and tokens", "اپائنٹمنٹ اور ٹوکن"), ("Tokens per doctor with the fee taken at booking (cash, card, JazzCash, Easypaisa or Raast), 80 mm token slips and a TV queue display that calls the next patient aloud.", "ہر ڈاکٹر کے الگ ٹوکن اور بکنگ پر فیس (کیش، کارڈ، جاز کیش، ایزی پیسہ یا راست)، 80 ملی میٹر ٹوکن سلپ اور TV قطار ڈسپلے جو اگلے مریض کو آواز سے بلاتا ہے۔")),
            (("OPD and prescriptions", "OPD اور نسخے"), ("Vitals and BMI, diagnosis with ICD-10, e-prescriptions from the formulary, repeat prescriptions, lab orders, and printed prescriptions with dosage in Urdu.", "وائٹلز اور BMI، ICD-10 کے ساتھ تشخیص، فارمولری سے ای نسخہ، دوبارہ نسخہ، لیب آرڈر، اور اردو میں خوراک کی ہدایات والا پرنٹ شدہ نسخہ۔")),
            (("Pharmacy", "فارمیسی"), ("POS with barcode search, batches and expiry sold first-expiring-first, purchases with bonus schemes, returns, near-expiry and low-stock reports, and a controlled-drug register.", "بارکوڈ تلاش والا POS، بیچ اور ایکسپائری جس میں پہلے ختم ہونے والا مال پہلے بکتا ہے، بونس اسکیم کے ساتھ خریداری، واپسی، قریب الختم اور کم اسٹاک رپورٹس، اور کنٹرولڈ ادویات کا رجسٹر۔")),
            (("Laboratory", "لیبارٹری"), ("Test catalogue with reference ranges, sample collection, results flagged high or low automatically, verification, and printed reports with a QR authenticity check.", "ریفرنس رینج کے ساتھ ٹیسٹ کیٹلاگ، سیمپل کلیکشن، خودکار ہائی یا لو نشان والے نتائج، تصدیق، اور QR سے تصدیق ہونے والی پرنٹ شدہ رپورٹ۔")),
            (("Wards and IPD", "وارڈز اور IPD"), ("A live bed board, admissions with deposits, MLC, a running bill, nursing notes, bed transfers, automatic room charges, discharge summaries and refunds of extra deposit.", "لائیو بیڈ بورڈ، ڈپازٹ کے ساتھ داخلہ، MLC، جاری بل، نرسنگ نوٹس، بیڈ ٹرانسفر، خودکار کمرہ چارجز، ڈسچارج سمری اور زائد ڈپازٹ کی واپسی۔")),
            (("Operation theatre", "آپریشن تھیٹر"), ("Surgery schedule per theatre with clash checks, the WHO surgical safety checklist before completion, and OT charges and surgeon share posted to the patient's bill.", "ہر تھیٹر کا سرجری شیڈول اور ٹکراؤ کی جانچ، مکمل کرنے سے پہلے WHO سرجیکل سیفٹی چیک لسٹ، اور OT چارجز اور سرجن شیئر مریض کے بل میں۔")),
            (("Billing, panels and Sehat Card", "بلنگ، پینل اور صحت کارڈ"), ("OPD, IPD, lab and pharmacy bills, partial payments, thermal and A4 prints, day-end cash closing, and panel, insurance and Sehat Card receivables with bulk settlement.", "OPD، IPD، لیب اور فارمیسی کے بل، جزوی ادائیگی، تھرمل اور A4 پرنٹ، دن کے آخر میں کیش کلوزنگ، اور پینل، انشورنس اور صحت کارڈ کی وصولیاں اور یکمشت سیٹلمنٹ۔")),
            (("Accounts and finance", "اکاؤنٹس اور فنانس"), ("Double-entry ledger posted automatically, vouchers, trial balance, income statement, balance sheet, bank reconciliation, expenses, and doctor share with withholding tax.", "خودکار ڈبل انٹری لیجر، واؤچرز، ٹرائل بیلنس، انکم اسٹیٹمنٹ، بیلنس شیٹ، بینک ری کنسیلی ایشن، اخراجات، اور ود ہولڈنگ ٹیکس کے ساتھ ڈاکٹر شیئر۔")),
            (("HR and payroll", "HR اور پے رول"), ("Staff records with PM&DC and PNC licence expiry alerts, attendance from ZKTeco biometric devices, and payroll with EOBI and salary income tax.", "PM&DC اور PNC لائسنس ختم ہونے کے الرٹس کے ساتھ اسٹاف ریکارڈ، ZKTeco بایومیٹرک مشین سے حاضری، اور EOBI اور تنخواہ پر انکم ٹیکس کے ساتھ پے رول۔")),
            (("Specialty units", "خصوصی یونٹس"), ("Blood bank with screening and cross-match, dialysis with separate machines for hepatitis patients, maternity with partograph and newborn registration, and radiology reports.", "اسکریننگ اور کراس میچ کے ساتھ بلڈ بینک، ہیپاٹائٹس کے مریضوں کے لیے الگ مشینوں کے ساتھ ڈائیلاسز، پارٹوگراف اور نومولود کی رجسٹریشن کے ساتھ میٹرنٹی، اور ریڈیالوجی رپورٹس۔")),
            (("Store and assets", "اسٹور اور اثاثے"), ("Indent, purchase order and goods received, stock per branch with transfers, and an equipment register with depreciation and service reminders.", "انڈینٹ، پرچیز آرڈر اور مال کی وصولی، ہر برانچ کا اسٹاک اور ٹرانسفر، اور فرسودگی اور سروس یاد دہانی کے ساتھ آلات کا رجسٹر۔")),
            (("Works offline", "انٹرنیٹ کے بغیر بھی"), ("During load-shedding, OPD bills, pharmacy sales and registrations keep working and sync automatically when the connection returns, without duplicate bills.", "لوڈ شیڈنگ میں بھی OPD بل، فارمیسی سیل اور رجسٹریشن جاری رہتی ہے، اور کنکشن واپس آتے ہی ڈپلیکیٹ بل کے بغیر خود بخود سنک ہو جاتی ہے۔")),
            (("SMS, WhatsApp and online payment", "SMS، واٹس ایپ اور آن لائن ادائیگی"), ("Token, lab-report-ready and appointment reminders by SMS or WhatsApp, bill payment links through the hospital's own JazzCash or Easypaisa account, and FBR invoices for the pharmacy.", "ٹوکن، لیب رپورٹ تیار اور اپائنٹمنٹ کی یاد دہانی SMS یا واٹس ایپ پر، ہسپتال کے اپنے جاز کیش یا ایزی پیسہ اکاؤنٹ سے بل کی ادائیگی کا لنک، اور فارمیسی کے لیے FBR انوائس۔")),
            (("Patient portal and video consultation", "مریض پورٹل اور ویڈیو مشاورت"), ("Patients log in with their mobile number to see reports, prescriptions and bills, and book a visit in person or by video call.", "مریض اپنے موبائل نمبر سے لاگ اِن کر کے رپورٹس، نسخے اور بل دیکھتے ہیں، اور خود آ کر یا ویڈیو کال پر وقت بک کرتے ہیں۔")),
            (("AI and voice", "AI اور آواز"), ("Discharge summary drafts written by AI (switched on per hospital) and voice dictation in English and Urdu.", "AI کے ذریعے ڈسچارج سمری کا مسودہ (ہر ہسپتال کی مرضی سے) اور انگریزی اور اردو میں بول کر لکھوانے کی سہولت۔")),
            (("Security and roles", "سیکیورٹی اور رولز"), ("Ten roles from reception to accounts, an audit log, discount limits, admin-only cancellations, and each hospital's data kept separate.", "ریسیپشن سے اکاؤنٹس تک دس رولز، آڈٹ لاگ، ڈسکاؤنٹ کی حد، صرف ایڈمن کی جانب سے منسوخی، اور ہر ہسپتال کا ڈیٹا الگ۔")),
        ],
        "who_title": ("For every kind of healthcare provider.", "ہر قسم کے طبی ادارے کے لیے۔"),
        "who": [("Hospitals", "ہسپتال"), ("Clinics", "کلینکس"), ("Maternity homes", "میٹرنٹی ہومز"), ("Diagnostic labs", "تشخیصی لیبارٹریز"),
                ("Dialysis centres", "ڈائیلاسز سینٹرز"), ("Hospital pharmacies", "ہسپتال فارمیسیز"), ("Multi-branch groups", "کئی برانچوں والے ادارے")],
        "shots_kind": "desktop",
        "shots": [
            ("bed-board.webp", ("Live bed board", "لائیو بیڈ بورڈ")),
            ("appointments.webp", ("Tokens per doctor", "ہر ڈاکٹر کے ٹوکن")),
            ("opd.webp", ("OPD doctor console", "OPD ڈاکٹر کنسول")),
            ("lab-results.webp", ("Lab results with high and low flags", "ہائی اور لو نشان کے ساتھ لیب نتائج")),
            ("lab-worklist.webp", ("Laboratory worklist", "لیبارٹری ورک لسٹ")),
            ("pharmacy-stock.webp", ("Pharmacy stock and expiry", "فارمیسی اسٹاک اور ایکسپائری")),
            ("operation-theatre.webp", ("Operation theatre schedule", "آپریشن تھیٹر شیڈول")),
            ("accounts.webp", ("Trial balance", "ٹرائل بیلنس")),
            ("hr-payroll.webp", ("Staff with licence alerts", "لائسنس الرٹس کے ساتھ اسٹاف")),
            ("patients.webp", ("Patient register", "مریضوں کا رجسٹر")),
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
    # Source: sabir1080/CyberCoinsAdventure (Godot 4.5 project, v1.0.0 Android and Windows builds).
    {
        "key": "game1",
        "video": {"youtube": "cskWjqVL_Rk"},
        "hero": "win-render.webp", "slug": "cyber-coins-adventure", "name": "Cyber Coins Adventure",
        "status": ("Free · name your own price", "مفت · جتنی چاہیں قیمت دیں"),
        "store": {"url": "https://techworld-ss.itch.io/cyber-coins-adventure",
                  "label": ("Play free on itch.io", "itch.io پر مفت کھیلیں")},
        "genre": ("3D platformer · Coin collecting", "3D پلیٹ فارمر · سکے جمع کریں"),
        "title": ("Collect, explore and conquer the Island of Coins.", "سکے جمع کریں، دریافت کریں اور سکوں کا جزیرہ فتح کریں۔"),
        "lede": ("Jump across floating cyber platforms, collect coins and squash the patrolling robots by landing on top of them. Touch one from the side and the run is over.",
                 "تیرتے سائبر پلیٹ فارمز پر چھلانگ لگائیں، سکے جمع کریں اور گشت کرتے روبوٹس کے اوپر کود کر انہیں کچل دیں۔ سائیڈ سے ٹکرائے تو گیم ختم۔"),
        "platforms": ["PLAY IN BROWSER", "WINDOWS · 53 MB", "ANDROID APK · 49 MB"],
        "shots_kind": "desktop",
        "shots": [
            ("level3-arena.webp", ("Level 3: the arena", "لیول 3: میدان")),
            ("level2-corridor.webp", ("Level 2: the corridor", "لیول 2: راہداری")),
            ("level2-platform.webp", ("Level 2: floating platform", "لیول 2: تیرتا پلیٹ فارم")),
            ("level3-bridge.webp", ("Level 3: the bridge", "لیول 3: پل")),
            ("level3-enemies.webp", ("Level 3: enemies ahead", "لیول 3: آگے دشمن")),
            ("game-over-render.webp", ("Caught by the enemies", "دشمنوں کی پکڑ میں")),
        ],
        "feat_title": ("What is in version 1.0.", "ورژن 1.0 میں کیا ہے۔"),
        "features": [
            (("Three levels", "تین لیولز"), ("Collect 30 coins on each level to unlock the next one.", "ہر لیول پر 30 سکے جمع کر کے اگلا لیول کھولیں۔")),
            (("Robot enemies", "روبوٹ دشمن"), ("Robots patrol the platforms and turn at walls and edges. Jump on them to squash them.", "روبوٹس پلیٹ فارمز پر گشت کرتے ہیں اور دیوار یا کنارے پر مڑ جاتے ہیں۔ ان پر کود کر انہیں کچل دیں۔")),
            (("Moving platforms", "چلتے پلیٹ فارمز"), ("Coloured blocks and moving platforms to time your jumps on.", "رنگین بلاکس اور چلتے پلیٹ فارمز جن پر صحیح وقت پر چھلانگ لگانی ہے۔")),
            (("Touch controls", "ٹچ کنٹرولز"), ("On Android, drag on the left to move, drag on the right to turn the camera, and tap to jump. Keyboard and mouse on Windows.", "اینڈرائیڈ پر بائیں طرف سے چلیں، دائیں طرف سے کیمرہ گھمائیں اور ٹیپ سے چھلانگ لگائیں۔ ونڈوز پر کی بورڈ اور ماؤس۔")),
            (("Sound and music", "آواز اور موسیقی"), ("Sound effects for coins, enemies and buttons, with background music.", "سکوں، دشمنوں اور بٹنوں کی آوازیں، پس منظر موسیقی کے ساتھ۔")),
            (("Menus and help", "مینیو اور مدد"), ("Title menu, help screen, pause menu, and win and game-over screens.", "ٹائٹل مینیو، مدد کی اسکرین، پاز مینیو، اور جیت اور گیم اوور کی اسکرینز۔")),
        ],
    },
    # Source: sabir1080/BatForceStrick (Godot 4.5 project; export presets for Windows, Android and Linux).
    {
        "key": "game2", "video": None, "hero": "main-menu.webp", "slug": "bat-force-strikes", "name": "Bat Force Strikes",
        "built_by": ("Built by the TechFlow Minds game team with the Godot engine, on top of GDQuest's Godot 4 starter project.",
                     "ٹیک فلو مائنڈز کی گیم ٹیم نے گوڈو انجن سے، GDQuest کے گوڈو 4 اسٹارٹر پروجیکٹ کی بنیاد پر بنایا۔"),
        "status": ("In development", "تیاری کے مراحل میں"),
        "genre": ("3D shooter · Action", "3D شوٹر · ایکشن"),
        "title": ("Stop the swarm at its source.", "غول کو اس کی جڑ سے روکیں۔"),
        "lede": ("Bats pour out of spawners and chase you across the arena. Shoot them down, destroy the spawners and clear each level before your health runs out.",
                 "اسپانرز سے چمگادڑیں نکل کر میدان میں آپ کا پیچھا کرتی ہیں۔ انہیں گرائیں، اسپانرز تباہ کریں اور صحت ختم ہونے سے پہلے ہر لیول صاف کریں۔"),
        "platforms": ["WINDOWS", "ANDROID", "LINUX"],
        "shots_kind": "desktop",
        "shots": [
            ("spawner-wave.webp", ("Level 1: bats leave the spawner", "لیول 1: اسپانر سے نکلتی چمگادڑیں")),
            ("desert-level.webp", ("Level 2: the desert arena", "لیول 2: صحرائی میدان")),
            ("level-3.webp", ("Level 3: health apple and bonus balls", "لیول 3: ہیلتھ ایپل اور بونس گیندیں")),
            ("briefing.webp", ("Mission briefing and controls", "مشن بریفنگ اور کنٹرولز")),
            ("high-scores.webp", ("Top 10 high scores", "ٹاپ 10 ہائی اسکورز")),
            ("main-menu.webp", ("Main menu", "مین مینیو")),
        ],
        "feat_title": ("How a round plays.", "ایک راؤنڈ کیسے کھیلا جاتا ہے۔"),
        "features": [
            (("Bat swarms", "چمگادڑوں کے غول"), ("Bats fly straight at you, and each one takes three hits.", "چمگادڑیں سیدھی آپ کی طرف آتی ہیں، اور ہر ایک کو گرانے کے لیے تین وار چاہئیں۔")),
            (("Destroy the spawners", "اسپانرز تباہ کریں"), ("Each spawner takes ten hits and dims as it weakens. Destroy them to stop new bats.", "ہر اسپانر دس وار میں تباہ ہوتا ہے اور کمزور ہوتے ہوئے مدھم پڑتا ہے۔ نئی چمگادڑیں روکنے کے لیے انہیں تباہ کریں۔")),
            (("Levels", "لیولز"), ("Twenty kills clear a level. Each new level opens with an intro camera and a new setting.", "بیس شکار پر لیول مکمل۔ ہر نیا لیول انٹرو کیمرے اور نئے ماحول کے ساتھ شروع ہوتا ہے۔")),
            (("Health and pickups", "صحت اور پک اپس"), ("A health bar and camera shake when you are hit. A health apple appears when you run low, and bonus balls float by to shoot.", "چوٹ لگنے پر ہیلتھ بار اور کیمرہ جھٹکا۔ صحت کم ہونے پر ہیلتھ ایپل آتا ہے، اور نشانہ لگانے کے لیے بونس گیندیں تیرتی ہیں۔")),
            (("Tactical map", "ٹیکٹیکل میپ"), ("A minimap shows where you are and where the spawners are.", "منی میپ دکھاتا ہے کہ آپ کہاں ہیں اور اسپانرز کہاں ہیں۔")),
            (("High scores", "ہائی اسکورز"), ("Enter your name on the high score table, which is saved between games.", "ہائی اسکور ٹیبل پر اپنا نام لکھیں، جو اگلی گیمز کے لیے محفوظ رہتا ہے۔")),
        ],
    },
]

ALL_PRODUCT_NAMES = [p["name"] for p in PRODUCTS] + ["Custom Software"] + [g["name"] for g in GAMES]
