# data_arabic_guides.py — PURE DATA, ZERO HTML
# شرح مبسط وبالخطوات باللغة العربية لكل باترن ومفهوم في Labs 1–7

ARABIC_GUIDES = {
    "oop_pillars": {
        "title_ar": "مفاهيم الـ OOP الأربعة (Encapsulation, Abstraction, Inheritance, Polymorphism)",
        "type_ar": "OOP Foundations — Lab 1",
        "simple_idea": "الـ OOP هم 4 أعمدة بتقوم عليهم كل الـ Design Patterns: (1) Encapsulation = تخبّي البيانات (private) وتتحكم فيها بـ getters/setters أو دوال، (2) Abstraction = تعرض المهم وتخبي التفاصيل ورا abstract class أو interface، (3) Inheritance = كلاس يورث صفات ودوال كلاس تاني بـ extends، (4) Polymorphism = نفس الدالة تتنفذ بأشكال مختلفة (Overloading وقت الكومبايل أو Overriding وقت التشغيل).",
        "spot_in_exam": "أول ما تلاقي في السؤال: (أخفي الرصيد/الباسورد private + تحقق شرط) = Encapsulation، (واجهة عامة أو abstract method) = Abstraction، (VIPUser يورث User) = Inheritance، (نفس الدالة بسلوك مختلف للـ VIP أو Parent p = new Child()) = Polymorphism.",
        "steps": [
            {
                "step": "1. Encapsulation (التغليف والحماية)",
                "detail": "اعمل المتغيرات private (زي balance و password) واكتب دوال تتحقق من القيم زي isValidPassword(p) و withdraw(amount) علشان لو اتغيرت القواعد الكود الخارجي ميتأثرش.",
            },
            {
                "step": "2. Abstraction (التجريد)",
                "detail": "افصل 'إيه المطلوب يتعمل' عن 'إزاي بيتعمل' باستخدام interface (زي PaymentMethod) أو abstract class (زي Shape فيها calculateArea()).",
            },
            {
                "step": "3. Inheritance (الوراثة)",
                "detail": "حط المشترك في كلاس الأب (User أو Transport) وخلي الأبناء يورثوا بـ extends ويبعتوا البيانات للأب بـ super(...).",
            },
            {
                "step": "4. Polymorphism (تعدد الأشكال) + Casting",
                "detail": "Overloading = نفس الاسم في نفس الكلاس بـ parameters مختلفة (مش بالـ return type!). Overriding = نفس التوقيع في الابن بـ @Override. Upcasting = Parent p = new Child(); و Downcasting = (Child) p.",
            },
        ],
        "watch_out": "غلط مشهور في الامتحان: الـ Method Overloading مينفعش بتغيير الـ return type بس! لازم تغيّر عدد أو نوع الـ parameters. وكمان في الـ Upcasting (Parent p = new Child()) مش هتقدر تنادي دوال الابن الخاصة غير بعد Downcasting.",
    },
    "abstract_vs_interface": {
        "title_ar": "الفرق بين Abstract Class و Interface في Java",
        "type_ar": "OOP Foundations — Lab 1",
        "simple_idea": "الـ Abstract Class زي 'نموذج أب نص جاهز': ممكن يكون جواه متغيرات عادية و constructors ودوال كاملة + دوال فاضية (abstract)، والكلاس الواحد يورث منه كلاس واحد بس (extends). أما الـ Interface فهو 'عقد مهارات صافي': دواله abstract وثوابته public static final بس، والكلاس يقدر ينفذ أكتر من interface مع بعض (implements A, B).",
        "spot_in_exam": "أول ما تلاقي سؤال بيقارن: (عايز أشارك fields ودوال جاهزة بين كلاسات متقاربة) -> Abstract Class. (عايز قدرات مختلفة أو Multiple Inheritance أو عقد موحّد لكلاسات ملهاش علاقة ببعض) -> Interface.",
        "steps": [
            {
                "step": "1. قاعدة الوراثة المتعددة (Multiple Inheritance)",
                "detail": "الكلاس في Java يعمل extends لكلاس واحد فقط (abstract أو عادي)، لكن يقدر يعمل implements لأكتر من interface في نفس الوقت.",
            },
            {
                "step": "2. المتغيرات والـ Modifiers",
                "detail": "الـ Abstract Class يقبل instance variables عادية و private/protected/public. الـ Interface ثوابته تلقائياً public static final ودواله تلقائياً public abstract.",
            },
            {
                "step": "3. قاعدة الـ Instantiation",
                "detail": "الاتنين ممنوع تعمل منهم new مباشرة! لازم كلاس concrete يورث/ينفذ الأول.",
            },
        ],
        "watch_out": "افتكر الفرق الذهبي: الـ Abstract Class بيوصف (IS-A مع حالة مشتركة وكود جاهز)، والـ Interface بيوصف (CAN-DO / عقد سلوك فقط بدون instance fields).",
    },
    "solid_principles": {
        "title_ar": "مبادئ SOLID الخمسة (SRP, OCP, LSP, ISP, DIP)",
        "type_ar": "SOLID Design Principles — Lab 2",
        "simple_idea": "الـ 5 قواعد اللي بتخلي الكود نضيف وسهل يتعدل من غير ما يبوظ: (S) كل كلاس ليه شغلانة واحدة بس، (O) تزوّد ميزات جديدة بكلاسات جديدة من غير ما تعدّل القديم، (L) أي كلاس ابن ينفع يتحط مكان أبوه من غير ما يضرب Exception، (I) متجبرش كلاس ينفذ دوال مش محتاجها في interface ضخم، (D) الكلاس الكبير يعتمد على interface مش على new لكلاس صغير.",
        "spot_in_exam": "في أسئلة Refactor: لقيت كلاس بيعمل 3 حاجات (شغل + خصم + إيميل) = كسر SRP. لقيت if/else طويلة على النوع = كسر OCP. لقيت كلاس ابن بيرمي UnsupportedOperationException = كسر LSP أو ISP. لقيت جوه كلاس عالي new EmailService() مباشرة = كسر DIP.",
        "steps": [
            {
                "step": "1. SRP (Single Responsibility)",
                "detail": "قسّم الكلاس اللي بيعمل أكتر من مهمة (مثلاً UserComponent أو OrderProcessor) لكلاسات صغيرة، كل كلاس ليه سبب واحد بس للتغيير.",
            },
            {
                "step": "2. OCP (Open / Closed)",
                "detail": "بدّل سلاسل if/else بتاع الأنواع (زي Regular / Premium أو Circle / Square) بـ Interface مشترك وكل نوع يبقى كلاس لوحده.",
            },
            {
                "step": "3. LSP (Liskov Substitution)",
                "detail": "خلي الوراثة منطقية: ReadOnlyDocument هو الأب وفيه open()، و WritableDocument يورثه ويزود save() بدل ما ReadOnlyDocument يضرب Exception!",
            },
            {
                "step": "4. ISP (Interface Segregation)",
                "detail": "قسّم الـ Interface الضخم (Printer فيه print+scan+fax) لـ interfaces صغيرة (Printable, Scannable, Faxable) عشان SimplePrinter ينفذ Printable بس.",
            },
            {
                "step": "5. DIP (Dependency Inversion)",
                "detail": "خلي High-level class (زي OrderProcessor أو UserService) ياخد Abstraction (NotificationService أو Notifier) في الـ Constructor بدل ما يعمل new EmailService() جواه.",
            },
        ],
        "watch_out": "الفرق بين LSP و ISP في الامتحان: لو كلاس ابن وارث دالة من كلاس أب وبيرمي Exception لأنه مبيعملهاش (زي ReadOnlyDocument.save()) ده غالباً LSP. لو كلاس عامل implements لـ Interface كبير فمضطر يكتب دوال فاضية/بـ Exception (زي SimplePrinter.fax()) ده ISP!",
    },
    "singleton": {
        "title_ar": "باترن الـ Singleton (نسخة واحدة فقط في السيستم كله)",
        "type_ar": "Creational Pattern — Lab 2",
        "simple_idea": "تخيّل إن النظام عندك فيه محاسب واحد بس (Accountant) أو كلاس إعدادات واحد أو Connection واحد للداتابيز. الـ Singleton بيمنع أي حد بره إنه يعمل new منه، وبيعمل دالة static اسمها getInstance() ترجّع دايماً نفس الـ Object الوحيد في كل البرنامج.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (نسخة واحدة فقط / only one instance)، (ممنوع عمل new من بره الكلاس)، (وصول عام من أي مكان / global access point)، أو مثال Accountant / Logger / Sun.",
        "steps": [
            {
                "step": "1. اعمل متغير private static من نفس نوع الكلاس",
                "detail": "مثلاً: private static Accountant instance; (ده اللي هيشيل النسخة الوحيدة). في الـ Eager بتعمل = new Accountant() فوراً؛ في الـ Lazy بتسيبه فاضي.",
            },
            {
                "step": "2. اقفل الـ Constructor خليه private!",
                "detail": "private Accountant(...) {} — دي أهم خطوة عشان أي كود بره يحاول يكتب new Accountant() يطلعله Compile Error.",
            },
            {
                "step": "3. اعمل دالة public static getInstance()",
                "detail": "في الـ Lazy initialization بتتشيك: if (instance == null) instance = new Accountant(...); وبعدها return instance;.",
            },
            {
                "step": "4. في الـ main اطلب النسخة بـ getInstance()",
                "detail": "Accountant a1 = Accountant.getInstance(); Accountant a2 = Accountant.getInstance(); وهتلاقي a1 == a2 بـ true.",
            },
        ],
        "watch_out": "أوعى تنسى تخلي الـ Constructor `private`! من غير private constructor أي حد يقدر يعمل new وتفقد فكرة الـ Singleton كلها. وكمان متنساش كلمة `static` على المتغير instance وعلى دالة getInstance().",
    },
    "prototype": {
        "title_ar": "باترن الـ Prototype (الاستنساخ من نسخة جاهزة)",
        "type_ar": "Creational Pattern — Lab 2",
        "simple_idea": "لو عندك Object مليان بيانات وتكوينه من الأول مكلف أو بطيء (أو بياناته private مش ظاهرة بره)، بدل ما تبنيه من الصفر كل مرة، بنخزّن نسخة أصلية جاهزة في Registry (HashMap)، ولما نحتاج نسخة جديدة نعملها clone() ونعدّل بس الحاجات البسيطة اللي اتغيرت!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (نسخ/استنساخ object جاهز)، (إنشاء من الصفر مكلف)، (كلمة Cloneable أو clone() أو Registry HashMap)، أو مثال محل أجهزة (Laptop / Tablet) أو ملابس (T-shirt / Denim).",
        "steps": [
            {
                "step": "1. نفّذ Interface الـ Cloneable في الكلاس الأساسي",
                "detail": "abstract class Device implements Cloneable وعمل Override لدالة public Object clone() throws CloneNotSupportedException { return super.clone(); }.",
            },
            {
                "step": "2. اعمل الـ Concrete Prototypes",
                "detail": "مثلاً Laptop extends Device و Tablet extends Device، مع خصائصهم الخاصة ودالة clone().",
            },
            {
                "step": "3. اعمل كلاس Registry (سجل النسخ الأصلية)",
                "detail": "جواه HashMap<String, Device> بيحط فيه نسخ افتراضية أول ما يشتغل (initialize)، وعنده دالة getClone(String name) تنادي registry.get(name).clone().",
            },
            {
                "step": "4. في الـ Client استنسخ وعدّل الفرق بس!",
                "detail": "Device d1 = r.getClone(\"Laptop\"); وبعدها d1.setManufacturer(\"Lenovo\"); من غير ما تكتب new Laptop(...) بـ 7 parameters!",
            },
        ],
        "watch_out": "في Java لو الكلاس معملش `implements Cloneable` وناديت `super.clone()` هيرمي `CloneNotSupportedException`! وكمان لو عندك lists أو objects جوه الكلاس، افتكر إن `super.clone()` بيعمل Shallow Copy فلازم Deep Copy لو محتاج تعدّلهم مستقلين.",
    },
    "factory_method": {
        "title_ar": "باترن الـ Factory Method (مصنع الإنشاء / Virtual Constructor)",
        "type_ar": "Creational Pattern — Lab 3",
        "simple_idea": "بدل ما الـ Client يكتب if/else ومليون `new` في كل حتة في الكود عشان يحدد هينشئ EmailNotification ولا SMS ولا PDF ولا Word، بنخبي تفاصيل الإنشاء جوه دالة مصنع (createProduct). في الـ Simple Factory بنحطها في كلاس Factory لوحده؛ وفي الـ Factory Method الأب بيعرف الدالة والابن (زي VIPUser) بيعملها @Override عشان يطلع منتجات VIP!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (إخفاء كود الـ new عن الـ Client)، (إنشاء منتج واحد من كذا نوع حسب مدخل أو نوع المستخدم)، (Subclasses decide which class to instantiate)، أو (Virtual Constructor / FileFactory).",
        "steps": [
            {
                "step": "1. اعمل الـ Product Abstraction",
                "detail": "Interface أو abstract class للمنتج (مثلاً abstract class Notification أو abstract class File بدوال open() و delete()).",
            },
            {
                "step": "2. اعمل الـ Concrete Products",
                "detail": "زي EmailNotification و SMSNotification (أو PDFFile و WordFile).",
            },
            {
                "step": "3. اعمل دالة المصنع (Simple Factory أو Factory Method)",
                "detail": "في Simple Factory: كلاس FileFactory فيه createFile(String type). في Factory Method: دالة createNotification(...) جوه User، وكلاس VIPUser يعملها @Override ويرجع VIPEmailNotification.",
            },
            {
                "step": "4. الـ Client يتعامل مع نوع الأب فقط",
                "detail": "الـ Client بياخد Notification أو File وميعرفش ولا يعتمد على الكلاسات الحقيقية اللي اتعملتلها new.",
            },
        ],
        "watch_out": "الفرق في الامتحان بين Factory Method و Abstract Factory: الـ Factory Method بينشئ (منتج واحد) زي File أو Notification. أما الـ Abstract Factory بينشئ (عيلة منتجات كاملة مترابطة) زي WindowsButton + WindowsCheckbox مع بعض.",
    },
    "abstract_factory": {
        "title_ar": "باترن الـ Abstract Factory (مصنع العائلات المترابطة)",
        "type_ar": "Creational Pattern — Lab 3",
        "simple_idea": "تخيّل إنك بتبني برنامج بيشتغل على Windows و macOS، وكل نظام ليه زرار (Button) و Checkbox خاص بيه. لو أنشأت كل عنصر لوحده ممكن بالغلط تحط زرار Windows مع Checkbox Mac! الـ Abstract Factory بيعمل مصنع واحد لكل عيلة (WindowsFactory و MacFactory) يضمن إن كل المنتجات اللي تطلع منه متناسقة من نفس العيلة.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (عائلات منتجات مترابطة / families of related objects)، (ضمان التناسق / consistency)، (تبديل العيلة كلها بسهولة زي Windows vs macOS أو Light vs Dark Theme)، ومصنع فيه أكتر من دالة create (createButton + createCheckbox).",
        "steps": [
            {
                "step": "1. اعمل Abstract Products لكل نوع منتج",
                "detail": "interface Button { void render(); } و interface Checkbox { void render(); }.",
            },
            {
                "step": "2. اعمل Concrete Products لكل عيلة",
                "detail": "عيلة Windows (WindowsButton, WindowsCheckbox) وعيلة Mac (MacButton, MacCheckbox).",
            },
            {
                "step": "3. اعمل Abstract Factory Interface",
                "detail": "interface GUIFactory فيها دالة إنشاء لكل منتج: Button createButton(); و Checkbox createCheckbox();.",
            },
            {
                "step": "4. اعمل Concrete Factories لكل عيلة",
                "detail": "WindowsFactory ترجّع منتجات Windows، و MacFactory ترجّع منتجات Mac.",
            },
            {
                "step": "5. الـ Client ياخد GUIFactory وبس",
                "detail": "كلاس Application بياخد GUIFactory في الـ Constructor وينادي createButton() و createCheckbox() من غير ما يعرف هما Windows ولا Mac!",
            },
        ],
        "watch_out": "عيوب الـ Abstract Factory سؤال مشهور: إضافة عيلة جديدة (زي LinuxFactory) سهلة جداً. لكن إضافة نوع منتج جديد (زي TextField) صعبة جداً لأنك هتضطر تعدل GUIFactory وكل الـ Concrete Factories!",
    },
    "builder": {
        "title_ar": "باترن الـ Builder (بناء الكائن المعقّد خطوة بخطوة)",
        "type_ar": "Creational Pattern — Lab 3",
        "simple_idea": "لو عندك كائن معقد بيتكوّن من خطوات أو أجزاء كتير اختيارية وإجبارية (زي Pizza ليها Dough و Sauce و Topping، أو Meal أو Cake فيها سكر وزبدة بنفس النوع)، عمل Constructors كتير بـ parameters طويلة هيعمل كوارث! الـ Builder بيفصل خطوات البناء في Builder classes وبيخلي Director (زي Waiter) يمشي على نفس الخطوات بالترتيب ويطلع منتجات مختلفة.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (كائن بيتبني خطوة بخطوة / step-by-step)، (Constructors كتير ومعقّدة / telescoping constructors)، (Director أو Waiter بيتحكم في خطوات التجميع)، أو نفس خطوات البناء بتطلع أشكال مختلفة (HawaiianPizza vs SpicyPizza).",
        "steps": [
            {
                "step": "1. اعمل كلاس الـ Product",
                "detail": "كلاس Pizza فيه الأجزاء (dough, sauce, topping) و setters ليهم.",
            },
            {
                "step": "2. اعمل Abstract Builder",
                "detail": "abstract class PizzaBuilder جواه protected Pizza pizza; ودالة createNewPizzaProduct() و getPizza() ودوال abstract لكل خطوة (buildDough, buildSauce, buildTopping).",
            },
            {
                "step": "3. اعمل Concrete Builders",
                "detail": "زي HawaiianPizzaBuilder و SpicyPizzaBuilder — كل واحد يملأ الأجزاء بطريقته.",
            },
            {
                "step": "4. اعمل كلاس الـ Director (زي Waiter)",
                "detail": "بياخد PizzaBuilder في setPizzaBuilder()، وفي constructPizza() ينفذ الخطوات بالترتيب: createNewPizzaProduct -> buildDough -> buildSauce -> buildTopping.",
            },
        ],
        "watch_out": "نقطة مهمّة من السلايد: حط دالة getPizza() / buildObject() في الـ Abstract Builder مش في كل Concrete Builder عشان متكررش الكود. والفرق بين Builder و Factory إن Builder بيبني على خطوات (step-by-step) إنما Factory بيرجّع المنتج في ضربة واحدة.",
    },
    "proxy": {
        "title_ar": "باترن الـ Proxy (الوكيل / الحارس)",
        "type_ar": "Structural Pattern — Lab 3",
        "simple_idea": "الـ Proxy يعني 'الوكيل' أو 'البواب'. بتعمل كلاس لابس نفس الـ Interface بتاع الخدمة الحقيقية (زي ProxyInternet قدام RealInternet أو CachedNetwork قدام Network). الـ Client بيكلم الـ Proxy وهو فاكره الخدمة الحقيقية، والـ Proxy يتأكد الأول من الصلاحيات (أو الـ Cache أو يمنع مواقع محظورة) ولو كله تمام يمرر الطلب للخدمة الحقيقية!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (التحكم في الوصول / access control / حجب مواقع)، (كاشينج / caching للطلبات المتكررة)، (تشغيل متأخر / lazy initialization)، أو (بديل بنفس الـ Interface يقف قبل الكائن الحقيقي).",
        "steps": [
            {
                "step": "1. اعمل Common Subject Interface",
                "detail": "interface Internet { void connectTo(String serverhost) throws Exception; }.",
            },
            {
                "step": "2. اعمل الكلاس الحقيقي (RealSubject)",
                "detail": "RealInternet implements Internet وبينفذ الاتصال الفعلي.",
            },
            {
                "step": "3. اعمل كلاس الـ Proxy بنفس الـ Interface",
                "detail": "ProxyInternet implements Internet وجواه مرجع للخدمة الحقيقية (private Internet internet = new RealInternet();).",
            },
            {
                "step": "4. نفّذ الفحص قبل التمرير",
                "detail": "في connectTo(): لو الموقع في bannedSites ارمي Exception(\"Access Denied\")، وإلا نادي internet.connectTo(serverhost).",
            },
        ],
        "watch_out": "فرق مهم بين Proxy و Decorator (اتكرر في Lab 3 و Lab 4!): الـ Proxy بيدير دورة حياة الكائن الحقيقي بنفسه عشان يتحكم في الوصول أو يعمل Cache. أما الـ Decorator فالـ Client هو اللي بيغلف الكائنات جوه بعض عشان يزوّد خصائص جديدة.",
    },
    "chain_of_responsibility": {
        "title_ar": "باترن الـ Chain of Responsibility (سلسلة المسؤولية)",
        "type_ar": "Behavioral Pattern — Lab 6",
        "simple_idea": "تخيّل طلب شراء في شركة: لو المبلغ <= 1,000 يوافق TeamLead، لو <= 10,000 يروح للـ Manager، لو <= 100,000 يروح للـ Director! بدل ما تكتب if-else ضخمة تربط المرسل بكل المديرين، بنربطهم في سلسلة (Chain) كل واحد معاه مرجع للي بعده (successor): يا إما يوافق، يا إما يمرر الطلب للي بعده.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (سلسلة معالجات / chain of handlers)، (كل مستوى ليه حد أو شرط، ولو مقدرش يمرّر للي بعده / successor)، (المُرسِل ميعرفش مين بالظبط اللي هينفذ الطلب)، أو مثال موافقات شراء / فلاتر / Context Help.",
        "steps": [
            {
                "step": "1. اعمل كلاس الطلب (Request)",
                "detail": "مثلاً class Purchase فيه item و amount.",
            },
            {
                "step": "2. اعمل Abstract Handler (Approver)",
                "detail": "جواه private Approver successor; ودالة setSuccessor(next) (الأفضل ترجّع next عشان fluent chaining)، ودالة final approve(Purchase r) بتجرب canApprove(r) وإلا تمرّر لـ successor.approve(r).",
            },
            {
                "step": "3. اعمل Concrete Handlers",
                "detail": "TeamLead, Manager, Director — كل كلاس يكتب شرطه البسيط (canApprove) وإجراءه (doApprove) وبس!",
            },
            {
                "step": "4. في الـ main اربط السلسلة وابعت لأول واحد",
                "detail": "a.setSuccessor(new Manager()).setSuccessor(new Director()); والـ Client ينادي a.approve(...) دايماً.",
            },
        ],
        "watch_out": "انتبه للعيب المشهور للـ Chain of Responsibility: استلام ومعالجة الطلب مش مضمونين! ممكن الطلب يعدّي على السلسلة كلها ومحدش يعالجه لو محطتش else في الآخر (Nobody can approve).",
    },
    "command": {
        "title_ar": "باترن الـ Command (تغليف الأمر في Object + Undo/Redo)",
        "type_ar": "Behavioral Pattern — Lab 6",
        "simple_idea": "تخيّل زرار في ريموت كنترول أو زرار Paste في محرر نصوص: الزرار (Invoker) مش مفروض يعرف تفاصيل التكييف ولا اللمبة ولا الـ Document! الحل إننا نحوّل كل طلب لـ Object صغير اسمه Command فيه دالتين execute() و undo(). وبما إن الأمر بقى Object، نقدر نخزّنه في Stack ونعمل Undo و Redo أو Queue بكل سهولة!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (تحويل طلب لـ object / encapsulate a request)، (دعم Undo / Redo أو Queue أو Log أو Macro)، (فصل الـ Invoker زي RemoteControl أو Button عن الـ Receiver زي Light/Fan/Document).",
        "steps": [
            {
                "step": "1. اعمل Command Interface",
                "detail": "interface Command { void execute(); void undo(); }.",
            },
            {
                "step": "2. اعمل Receivers",
                "detail": "الكلاسات اللي بتنفذ الشغل الفعلي وميعرفوش حاجة عن الـ Command (زي Light, Fan, Document).",
            },
            {
                "step": "3. اعمل ConcreteCommands",
                "detail": "زي LightOn, FanSpeed, InsertCmd, DeleteCmd — كل واحد شايل مرجع للـ Receiver، ولو الـ undo محتاج بيانات قديمة (زي previous speed أو deleted text) بيحفظها جواه وقت execute()!",
            },
            {
                "step": "4. اعمل Invoker (زي RemoteControl أو Editor)",
                "detail": "بينادي c.execute() بس؛ ولو فيه Undo/Redo بيمسك undoStack و redoStack (ولما ينفذ أمر جديد يمسح الـ redoStack!).",
            },
        ],
        "watch_out": "في الامتحان افتكر قاعدتين: (1) أي أمر بيدمر/يغير قيمة (زي FanSpeed أو DeleteCmd) لازم يحفظ القيمة القديمة جوه execute() عشان undo() يقدر يرجّعها، (2) في الـ Editor لما تشغّل أمر جديد، لازم تعمل redoStack.clear()!",
    },
    "mediator": {
        "title_ar": "باترن الـ Mediator (الوسيط المركزي بين الزملاء)",
        "type_ar": "Behavioral Pattern — Lab 6",
        "simple_idea": "تخيّل فورمة تسجيل فيها CheckBox و TextBoxes و Button: لو كل عنصر احتاج يكلم العناصر التانية مباشرة هيبقى فيه شبكة أسلاك متشابكة (many-to-many) ومش هتقدر تعيد استخدام أي عنصر لوحده! الـ Mediator بيحط 'منسّق' في النص (زي LoginDialog أو برج مراقبة مطار أو غرفة شات): العناصر بتبلغ الوسيط بس لما تتغير، والوسيط هو اللي يقرّر مين يظهر ومين يتقفل.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (كائنات كتير بتتفاعل مع بعض وممنوع يعرفوا بعض مباشرة)، (تحويل many-to-many لـ one-to-many)، (Dialog / Form / Chat room / Air traffic control)، وكلاس Colleague بيبعت notify/changed للوسيط.",
        "steps": [
            {
                "step": "1. اعمل Mediator Interface",
                "detail": "interface DialogMediator { void widgetChanged(Widget w); }.",
            },
            {
                "step": "2. اعمل Abstract Colleague (Widget)",
                "detail": "جواه protected final DialogMediator dialog; ودالة changed() اللي بتنادي dialog.widgetChanged(this).",
            },
            {
                "step": "3. اعمل Concrete Colleagues",
                "detail": "CheckBox, TextBox, Button — كل واحد عند تغييره بينادي changed() وبس؛ ولا واحد فيهم يعرف التانيين!",
            },
            {
                "step": "4. اعمل ConcreteMediator (LoginDialog)",
                "detail": "بيمتلك كل الـ widgets وبيكتب كل قواعد التفاعل في مكان واحد جوه widgetChanged(Widget w).",
            },
        ],
        "watch_out": "الفرق بين Mediator و Observer: الـ Observer بيعمل بث في اتجاه واحد (Subject يبلّغ Observers مستقلين). أما الـ Mediator بينسّق تفاعل رايح جاي بين Colleagues أقران عشان ميمسكوش references لبعض.",
    },
    "memento": {
        "title_ar": "باترن الـ Memento (أخذ لقطة/Snapshot من غير كسر الـ Encapsulation)",
        "type_ar": "Behavioral Pattern — Lab 7",
        "simple_idea": "عايزين نحفظ نسخ احتياطية (Checkpoints) من حالة كائن (زي نص ومؤشر Editor) عشان نقدر نرجعلها بعدين (Undo)، بس بشرط خطير: ممنوع نخلي الحقول public وممنوع كلاس الـ History يقدر يقرأ أو يعدّل اللي جوه النسخة! الحل إن الكائن (Originator) يصنع كبسولة مقفولة اسمها Memento (كلاس static nested ببيانات private) ويسلمها للـ Caretaker (History) يحفظها في Stack ويرجّعها وقت ما نحتاج.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (حفظ واستعادة حالة كائن / snapshot / checkpoint)، (بدون كسر الـ Encapsulation)، (History/Caretaker ميشوفش البيانات)، وكلمات Originator / Memento / Caretaker أو Wide vs Narrow interface.",
        "steps": [
            {
                "step": "1. اعمل Originator (Editor) بالبيانات الـ private",
                "detail": "جواه private String text و private int cursor، ودالتين save() ترجّع Memento و restore(Memento m).",
            },
            {
                "step": "2. اعمل Memento كـ Nested Static Class جوه Originator",
                "detail": "static class Memento فيها private final text, cursor و private Constructor — وبكده Editor بس اللي يقدر يبنيها ويقرأها (Wide interface)!",
            },
            {
                "step": "3. اعمل Caretaker (History)",
                "detail": "بيمسك Deque<Editor.Memento> بـ push(m) و pop() من غير ما يلمس أي حقل جوه Memento (Narrow interface).",
            },
        ],
        "watch_out": "الفرق بين Memento و Command في الـ Undo: الـ Command بيحفظ (الفعل/العملية) في Object بـ execute()/undo(). أما الـ Memento بيحفظ (لقطة للحالة الداخلية نفسها) بدون ما يكسر الـ Encapsulation!",
    },
    "observer": {
        "title_ar": "باترن الـ Observer (المُراقِب / النشر والاشتراك)",
        "type_ar": "Behavioral Pattern — Lab 7",
        "simple_idea": "تخيّل محطة أرصاد جوية (Subject) وعندك كذا شاشة عرض (CurrentDisplay, StatsDisplay): لما درجة الحرارة تتغير، كل الشاشات المشتركة لازم تتحدّث أوتوماتيك من غير ما المحطة تعرف أسماء كلاسات الشاشات ولا عددهم! الشاشات بتعمل attach() للاشتراك و detach() لإلغاء الاشتراك.",
        "spot_in_exam": "أول ما تلاقي في السؤال: (علاقة one-to-many)، (لما كائن يتغير كل المعتمدين عليه يتبلغوا أوتوماتيك)، (اشتراك وإلغاء اشتراك وقت التشغيل: attach / detach / subscribe)، أو مثال WeatherStation / YouTube / Stock ticker.",
        "steps": [
            {
                "step": "1. اعمل Observer Interface",
                "detail": "interface Observer { void update(); }.",
            },
            {
                "step": "2. اعمل Abstract Subject",
                "detail": "جواه List<Observer> observers، ودوال attach(o) و detach(o) و protected void notifyObservers() تلف عليهم وتنادي o.update().",
            },
            {
                "step": "3. اعمل ConcreteSubject (WeatherStation)",
                "detail": "بيخزّن الحالة (temperature)، وفي setTemperature(t) يحدّث الحالة الأول وبعدين ينادي notifyObservers()!",
            },
            {
                "step": "4. اعمل ConcreteObservers (Pull Model)",
                "detail": "كل Display بيمسك مرجع للـ WeatherStation، يسجل نفسه بـ station.attach(this)، وجوه update() يسحب القيمة بـ station.getTemperature().",
            },
        ],
        "watch_out": "غلط قاتل في الكود: لازم في setTemperature(t) تحفظ القيمة الجديدة (this.temperature = t;) الأول وبعدين تنادي notifyObservers()! لو بدلتهم الشاشات هتسحب القيمة القديمة!",
    },
    "state": {
        "title_ar": "باترن الـ State (تغيير السلوك حسب الحالة الداخلية)",
        "type_ar": "Behavioral Pattern — Lab 7",
        "simple_idea": "تخيّل ماكينة بيع (VendingMachine): سلوك pressButton() و insertCoin() بيتغير تماماً حسب الماكينة دلوقتي NoCoin ولا HasCoin ولا SoldOut! بدل ما تكرر نفس سلسلة if-else في كل دالة، بنحط كل حالة في كلاس لوحده بينفذ State Interface، والماكينة بتحوّل الشغل لكلاس الحالة الحالية (state.pressButton()) وكأن الماكينة بتغيّر نوعها!",
        "spot_in_exam": "أول ما تلاقي في السؤال: (كائن سلوكه بيتغير لما حالته الداخلية تتغير)، (سلاسل if/else متكررة في كل دالة بتشيك على متغير state)، (انتقالات واضحة بين حالات زي NoCoin -> HasCoin -> SoldOut أو TCPConnection).",
        "steps": [
            {
                "step": "1. اعمل State Interface",
                "detail": "فيه كل العمليات اللي بتعتمد على الحالة (مثلاً insertCoin() و pressButton()).",
            },
            {
                "step": "2. اعمل Context (VendingMachine)",
                "detail": "بيحتفظ بالحالات (noCoin, hasCoin, soldOut) ومرجع State الحالي + setState(State s)، وكل دالة فيه بتفوّض ببساطة لـ state.method() من غير أي if/else!",
            },
            {
                "step": "3. اعمل ConcreteState لكل حالة",
                "detail": "NoCoin, HasCoin, SoldOut — كل واحد بياخد مرجع للـ VendingMachine عشان ينفذ ويغيّر الحالة بـ vm.setState(...).",
            },
        ],
        "watch_out": "الفرق الشهير جداً في الامتحان بين State و Strategy: الاتنين نفس شكل الـ UML تقريباً! لكن في Strategy الـ Client هو اللي بيختار خوارزمية واحدة من بره والخوارزميات متعرفش بعض (Paypal vs CreditCard). أما في State الكائن بيتنقل جوه دوره حياته والحالات نفسها بتنقل بعضها بـ setState()!",
    },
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
