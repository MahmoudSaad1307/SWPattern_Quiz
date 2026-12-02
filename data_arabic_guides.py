# data_arabic_guides.py — PURE DATA, ZERO HTML
# شرح مبسط وبالخطوات باللغة العربية لكل باترن في Lab 4 و Lab 5

ARABIC_GUIDES = {
    "decorator": {
        "title_ar": "باترن الـ Decorator (المُغَلِّف / الإضافات الديناميكية)",
        "type_ar": "Structural Pattern — Lab 4",
        "simple_idea": "تخيّل إن عندك كوباية قهوة سادة (أو File عادي، أو دايرة)، وعايز تزوّد عليها إضافات وقت التشغيل (لبن + سكر + كراميل، أو تشفير + ضغط) من غير ما تعدّل الكلاس الأصلي (احتراماً لمبدأ Open-Closed) ومن غير ما تعمل 50 Subclass لكل تركيبة ممكنة! الفكرة إننا بنغلف الـ Object جوه Wrapper لابس نفس الـ Interface.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (إضافة مميزات أو خصائص اختيارية فوق object أساسي وقت الـ runtime) + (ممكن نركّب أكتر من ميزة فوق بعض زي تشفير + ضغط أو إضافات قهوة) + (من غير تعديل الكلاس الأصلي أو تكاثر الـ subclasses).",
        "steps": [
            {
                "step": "1. اعمل الـ Interface الأساسي (Component)",
                "detail": "تكتب فيه الدوال الأساسية اللي كل الحاجات بتنفذها (مثلاً: interface Shape فيها void draw(); أو interface Coffee فيها getCost()).",
            },
            {
                "step": "2. اعمل الكلاس الأساسي (Concrete Component)",
                "detail": "يعمل implements للـ Interface وينفذ الشغل العادي من غير إضافات (مثلاً: Circle أو NormalFile أو SimpleCoffee).",
            },
            {
                "step": "3. اعمل Abstract Decorator (الخطوة الذهبية!)",
                "detail": "كلاس abstract بيعمل حاجتين في نفس الوقت: بيعمل implements لنفس الـ Interface، وكمان جواه attribute من نفس نوع الـ Interface (protected Shape decoratedShape;) بياخده في الـ Constructor وينادي دالته.",
            },
            {
                "step": "4. اعمل Concrete Decorators لكل إضافة",
                "detail": "كل إضافة في كلاس لوحدها بتعمل extends للـ Abstract Decorator، وتبعت الـ object لـ super(obj)، وفي الدالة بتنفذ الشغل القديم الأول (super.draw() أو decoratedShape.draw()) وبعدها تزوّد الإضافة الجديدة (زي Border Color: Red).",
            },
            {
                "step": "5. في الـ main غلّفهم جوه بعض!",
                "detail": "الـ Client يركّب الإضافات بالترتيب اللي عايزه وقت التشغيل: Shape redCircle = new RedShapeDecorator(new Circle()); وتقدر تغلف كذا طبقة فوق بعض.",
            },
        ],
        "watch_out": "أوعى تتلخبط بين Decorator و Strategy: في الـ Decorator إنت بتـ(تزوّد/تركّب) طبقات فوق بعض وكلها بتشتغل مع بعض (SMS + Email + Slack). أما في الـ Strategy إنت بتـ(تختار بديل واحد بس) يا PayPal يا CreditCard.",
    },
    "facade": {
        "title_ar": "باترن الـ Facade (الواجهة المبسّطة)",
        "type_ar": "Structural Pattern — Lab 4",
        "simple_idea": "كلمة Facade معناها (واجهة المبنى). تخيّل إنك بتكلم خدمة عملاء محل بالتليفون: إنت مش محتاج تكلم المخزن وبعدين المحاسبة وبعدين الشحن بنفسك — إنت بتكلم موظف واحد (Operator / ShopKeeper / HotelKeeper) وهو بيدير كل السيستم المعقّد من وراك ويديلك النتيجة بسهولة!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (سيستم معقد فيه كذا كلاس/خدمة) وعايزين (واجهة واحدة بسيطة / كلاس واحد زي Keeper أو Manager أو Controller) يخبي التعقيد ده عن الـ Client ويخلّيه ينادي دالة واحدة سهلة.",
        "steps": [
            {
                "step": "1. حدد كلاسات السيستم الداخلي (Subsystems)",
                "detail": "اعمل الـ Interface المشترك (لو موجود زي MobileShop أو Hotel) واكتب الكلاسات الداخلية اللي بتعمل الشغل الفعلي (زي Iphone, Samsung, Blackberry أو Projector, Lights, SoundSystem).",
            },
            {
                "step": "2. اعمل كلاس الـ Facade (الواجهة الواحدة)",
                "detail": "كلاس واحد بسيط (زي ShopKeeper أو HotelKeeper أو HomeTheaterFacade) وجواه private references لكل كلاسات السيستم الداخلي.",
            },
            {
                "step": "3. جهّز الكلاسات جوه الـ Facade",
                "detail": "جوه الـ Constructor بتاع الـ Facade (أو جوه دواله)، هو اللي بيعمل new لكل كلاس داخلي بدل ما الـ Client يشيل الهم ده.",
            },
            {
                "step": "4. اكتب دوال بسيطة للـ Client",
                "detail": "مثلاً دالة iphoneSale() تنادي جواها iphone.modelNo() و iphone.price() بالترتيب الصح، أو watchMovie() تظبط النور والصوت والبروجيكتور في خطوة واحدة.",
            },
            {
                "step": "5. في الـ main الـ Client يكلم الـ Facade بس",
                "detail": "الـ Client يعمل new ShopKeeper() وينادي sk.iphoneSale() من غير ما يعرف أي تفاصيل عن الكلاسات اللي جوه.",
            },
        ],
        "watch_out": "أوعى تتلخبط بين Facade و Adapter: الـ Facade بيعمل واجهة جديدة (بسيطة) تخبّي كذا كلاس معقّد وراها. أما الـ Adapter بيحوّل كلاس واحد (غير متوافق) علشان يركب على Interface معيّن الـ Client مستنيه.",
    },
    "adapter": {
        "title_ar": "باترن الـ Adapter (المُحوِّل / الوصلة)",
        "type_ar": "Structural Pattern — Lab 4",
        "simple_idea": "زي وصلة الشاحن أو وصلة USB لـ Ethernet بالظبط! عندك موبايل جديد فتحته Type-C (ده اللي الـ Client عايزه)، وعندك باور بانك قديم فتحته Micro-USB (كلاس قديم موجود ومش هينفع تغيّره). الحل نعمل كلاس Adapter في النص ياخد الـ Micro-USB ويترجمه لـ Type-C.",
        "spot_in_exam": "أول ما تلاقي في السؤال كلمات زي: (غير متوافقين / incompatible interfaces)، (كلاس قديم / legacy class مينفعش نعدّله)، (تحويل وحدات زي MPH إلى km/h أو دولار لسنت أو XML لـ JSON)، أو (توصيل جهاز جديد بقديم).",
        "steps": [
            {
                "step": "1. اعمل الـ Target Interface (اللي الـ Client مستنيه)",
                "detail": "ده الشكل الجديد اللي الكود بتاعك شغال بيه (مثلاً: interface IChargerTypeC { void chargeTypeC(); } أو MovableAdapter).",
            },
            {
                "step": "2. حدد كلاس الـ Adaptee (الكلاس القديم الغير متوافق)",
                "detail": "الكلاس اللي موجود أصلاً وليه دالة مختلفة في الاسم أو الوحدة (مثلاً: ChargerMicroUSB فيه chargeMicroUSB() أو OldBankSystem).",
            },
            {
                "step": "3. اعمل كلاس الـ Adapter",
                "detail": "بيعمل implements للـ Target Interface (عشان الـ Client يقبله!) وجواه private attribute من نوع الـ Adaptee بياخده في الـ Constructor.",
            },
            {
                "step": "4. اكتب كود الترجمة/التحويل جوه الدالة",
                "detail": "تعمل @Override لدالة الـ Target (زي chargeTypeC() أو getSpeed()) وجواها تحوّل القيمة (زي mph * 1.60934) وتنادي دالة الـ Adaptee.",
            },
            {
                "step": "5. في الـ main مرّر القديم جوه الـ Adapter",
                "detail": "ChargerMicroUSB old = new ChargerMicroUSB(); ثم IChargerTypeC adapter = new ChargerAdapter(old); وتنادي adapter.chargeTypeC(); عادي جداً!",
            },
        ],
        "watch_out": "أوعى تتلخبط بين Adapter و Bridge: الـ Adapter بنستخدمه (بعد) ما الكلاسات تكون موجودة ومش متوافقة فنصلّح المشكلة بوصلة. أما الـ Bridge بنصممه (من الأول) عشان نفصل شجرتين كلاسات عن بعض.",
    },
    "bridge": {
        "title_ar": "باترن الـ Bridge (الكوبري بين شجرتين مستقلتين)",
        "type_ar": "Structural Pattern — Lab 5",
        "simple_idea": "تخيّل إن عندك وسائل مواصلات (عربية، طيارة) وعندك أنواع مواتير (بنزين، كهرباء). لو عملت وراثة عادية هتضطر تعمل: عربية بنزين، عربية كهرباء، طيارة بنزين، طيارة كهرباء (M × N كلاس!). الـ Bridge بيفصل (الكيان/Abstraction: العربية والطيارة) عن (التنفيذ/Implementation: الموتور) في شجرتين منفصلتين ويربطهم بكوبري Composition!",
        "spot_in_exam": "أول ما تلاقي في السؤال بُعدين مستقلين بيتغيّروا لوحدهم (زي وسيلة مواصلات × نوع موتور، أو ريموت × جهاز TV/Radio، أو شكل × أداة رسم، أو واجهة GUI × نظام تشغيل) ومحتاج تمنع انفجار عدد الكلاسات (M × N).",
        "steps": [
            {
                "step": "1. اعمل الـ Implementor Interface (التنفيذ: بيعمل إيه؟)",
                "detail": "Interface بيمثّل السلوك أو المحرّك (مثلاً: interface Engine فيها start() و move()، أو interface Device فيها turnOn()).",
            },
            {
                "step": "2. اعمل الـ Concrete Implementors",
                "detail": "الكلاسات اللي بتنفّذ الشجرة التانية (زي GasEngine و ElectricEngine، أو TV و Radio).",
            },
            {
                "step": "3. اعمل الـ Abstraction (الكيان: هو إيه؟ + الكوبري!)",
                "detail": "كلاس abstract (زي abstract class Transport) وجواه reference للـ Implementor (protected Engine engine;) بياخده في الـ Constructor — ده بالظبط هو (الكوبري / Bridge)!",
            },
            {
                "step": "4. اعمل الـ Refined Abstractions",
                "detail": "الكلاسات اللي بتورث من الـ Abstraction (زي Car extends Transport و Plane extends Transport)، بتبعت الـ engine لـ super(engine) وتستخدم engine.move() جوه دوالها.",
            },
            {
                "step": "5. في الـ main ركّب أي كيان مع أي تنفيذ!",
                "detail": "Transport t1 = new Car(new GasEngine()); و Transport t2 = new Plane(new ElectricEngine()); وكده تقدر تزوّد وسيلة جديدة أو موتور جديد من غير ما تعدّل التاني.",
            },
        ],
        "watch_out": "الفرق السريع في الامتحان: في الـ Bridge عندك (شجرتين كاملين) بيكبروا لوحدهم (Car/Plane × Gas/Electric). أما في الـ Strategy عندك كلاس Context واحد بس (زي ShoppingCart) وبتبدّل جواه خوارزمية واحدة.",
    },
    "flyweight": {
        "title_ar": "باترن الـ Flyweight (توفير الـ RAM ومشاركة البيانات المتكررة)",
        "type_ar": "Structural Pattern — Lab 5",
        "simple_idea": "تخيّل إنك بتعمل لعبة فيها مليون شجرة في غابة (أو محرر نصوص فيه مليون حرف). لو كل شجرة خزّنت جواها الاسم واللون والصورة (Texture) الـ RAM هتنفجر! الحل إننا نقسم البيانات لنوعين: بيانات مشتركة ثابتة (Intrinsic) نخزّنها مرة واحدة في Cache (HashMap) ونشاركها، وبيانات مختلفة لكل عنصر (Extrinsic زي x و y) نخليها لوحدها.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (ملايين أو آلاف الـ objects)، (مشكلة ذاكرة / RAM)، (بيانات مكررة كتير زي لون وشكل شجرة أو خط وحجم حرف)، وفيه جزء تاني مختلف لكل عنصر (زي الإحداثيات x,y أو row,col).",
        "steps": [
            {
                "step": "1. افصل البيانات: إيه المشترك وإيه المختلف؟",
                "detail": "المشترك الثابت = Intrinsic State (زي name, color, font, size). المختلف لكل عنصر = Extrinsic State (زي x, y أو row, col).",
            },
            {
                "step": "2. اعمل كلاس الـ Flyweight (للبيانات المشتركة بس)",
                "detail": "مثلاً class TreeType فيه name و color بس، وفيه دالة draw(int x, int y) بتستقبل البيانات المختلفة كـ parameters.",
            },
            {
                "step": "3. اعمل الـ Flyweight Factory (أهم كلاس — فيه HashMap!)",
                "detail": "كلاس TreeFactory فيه static Map<String, TreeType> cache = new HashMap<>(); ودالة getTreeType(name, color) تتأكد: لو موجود في الـ Map رجّعه فوراً، ولو (result == null) اعمل new وحطه في الـ Map ورجّعه.",
            },
            {
                "step": "4. اعمل كلاس الـ Context (للبيانات المختلفة + مرجع للـ Flyweight)",
                "detail": "مثلاً class Tree فيه x و y و TreeType type (مرجع خفيف بدل تكرار البيانات التقيلة)، ودالة draw() بتنادي type.draw(x, y).",
            },
            {
                "step": "5. في الـ Client (زي Forest) اطلب النوع من الـ Factory",
                "detail": "لما تزرع مليون شجرة، تنادي TreeFactory.getTreeType(name, color) فبيعمل 3 أو 4 TreeType بس في الـ RAM مهما زرعت ملايين الأشجار!",
            },
        ],
        "watch_out": "غلط شائع في السلايد لازم تتجنبه في الكود: اتأكد إن الـ key اللي بتعمل بيه cache.get(key) هو نفسه بالظبط اللي بتعمل بيه cache.put(key, result) (مثلاً String key = name + \"_\" + color;).",
    },
    "strategy": {
        "title_ar": "باترن الـ Strategy (تبديل الخوارزميات وقت التشغيل)",
        "type_ar": "Behavioral Pattern (الوحيد السلوكي!) — Lab 5",
        "simple_idea": "الاسم التاني ليه (Policy Pattern). عندك مهمة واحدة (زي الدفع في موقع تسوق، أو حساب طريق في الخرايط، أو الترتيب) وليها كذا طريقة/خوارزمية (PayPal أو CreditCard، أو عربية أو مشي). بدل ما تكتب if-else طويلة، بنحط كل خوارزمية في كلاس لوحدها ونخلي الـ Client يختار أو يبدّل بينهم وقت الـ runtime!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (أكتر من خوارزمية أو طريقة لنفس المهمة)، (العميل بيختار الطريقة وقت التشغيل runtime زي طرق دفع أو خصومات أو طرق ترتيب زي Collections.sort + Comparator)، وممنوع الزحمة بـ if-else.",
        "steps": [
            {
                "step": "1. اعمل الـ Strategy Interface",
                "detail": "Interface موحّد فيه الدالة اللي كل الخوارزميات بتنفذها (مثلاً: interface PaymentStrategy { void pay(int amount); }).",
            },
            {
                "step": "2. اعمل Concrete Strategy لكل خوارزمية",
                "detail": "كل طريقة في كلاس لوحدها بتعمل implements للـ Interface (مثلاً: PaypalStrategy و CreditCardStrategy).",
            },
            {
                "step": "3. اعمل كلاس الـ Context (زي ShoppingCart أو Navigator)",
                "detail": "ده الكلاس اللي بيستخدم الخوارزمية؛ وليه طريقتين صح في Java: إما ياخد الـ Strategy كـ parameter جوه الدالة (cart.pay(PaymentStrategy p)) زي مثال اللاب، أو يخزّنها كـ field مع setStrategy(Strategy s).",
            },
            {
                "step": "4. فوّض التنفيذ للـ Strategy",
                "detail": "جوه الـ Context متكتبش تفاصيل الدفع ولا if-else — بس نادي paymentMethod.pay(amount); وهو أوتوماتيك هينفذ الخوارزمية المختارة.",
            },
            {
                "step": "5. في الـ main اختار أو بدّل الخوارزمية براحتك",
                "detail": "cart.pay(new PaypalStrategy(...)); أو cart.pay(new CreditCardStrategy(...)); ولو حبيت تزود ApplePay مستقبلاً بتعمل كلاس جديد بس من غير ما تلمس ShoppingCart!",
            },
        ],
        "watch_out": "افتكر دايماً: Strategy هو الباترن الـ Behavioral الوحيد في Lab 4 و Lab 5 (الخمسة التانيين كلهم Structural). والفرق بينه وبين Decorator إن Strategy (اختيار بديل واحد)، أما Decorator (تراكم إضافات فوق بعض).",
    },
}
