# data_lab4_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 4: Decorator, Facade, Adapter (Structural Patterns)

LAB4_PATTERNS = [
    {
        "id": "decorator",
        "lab": 4,
        "name": "Decorator Pattern",
        "category": "Structural",
        "icon": "🎀",
        "color": "cyan",
        "tagline": "Wrap an object dynamically to stack extra behaviors at runtime without modifying the original class (Open-Closed Principle).",
        "when_to_spot": [
            "Need to add extra features/responsibilities dynamically at runtime (e.g., Encryption + Compression + Lowercase on a File, or Red Border on a Shape).",
            "Using inheritance would create a subclass explosion for every feature combination (EncryptedCompressedFile, EncryptedLowercaseFile, ...).",
            "Must follow Open-Closed Principle: extend behavior WITHOUT editing the existing class.",
            "Client controls wrapping order by stacking wrappers: new B(new A(baseObj)).",
        ],
        "key_notes": [
            "Uses COMPOSITION instead of inheritance — wrapper implements the SAME interface AND holds a reference to an object of that interface.",
            "Inheritance is static (cannot alter an existing object at runtime) and single-parent only in Java.",
            "Decorator vs Proxy (Slide 15): Both use composition & delegation, but Proxy manages service lifecycle itself with the same interface, whereas Decorator composition is controlled by the client to enhance behavior.",
            "Decorator vs Strategy (Lab 5 Note): Decorator ADDS/STACKS extra behaviors around an object; Strategy REPLACES one algorithm with another.",
        ],
        "blueprint_steps": [
            "1. Create Component Interface defining base operations (e.g., interface Shape { void draw(); }).",
            "2. Create Concrete Component(s) implementing the interface (e.g., Circle, Rectangle).",
            "3. Create Abstract Decorator implementing the SAME interface AND holding a reference attribute of that interface type (protected Shape decoratedShape;) initialized via constructor, delegating the method call.",
            "4. Create Concrete Decorator(s) extending the abstract decorator, calling super(obj), overriding the method to call base behavior + extra functionality.",
            "5. Client wraps objects dynamically: Shape redCircle = new RedShapeDecorator(new Circle());",
        ],
        "skeleton_code": """// 1. Component Interface
public interface Component {
    void operation();
}

// 2. Concrete Component
public class ConcreteComponent implements Component {
    @Override
    public void operation() {
        System.out.println("Base behavior");
    }
}

// 3. Abstract Decorator (IS-A Component AND HAS-A Component)
public abstract class BaseDecorator implements Component {
    protected Component wrapped;

    public BaseDecorator(Component wrapped) {
        this.wrapped = wrapped;
    }

    @Override
    public void operation() {
        wrapped.operation();
    }
}

// 4. Concrete Decorator
public class ExtraFeatureDecorator extends BaseDecorator {
    public ExtraFeatureDecorator(Component wrapped) {
        super(wrapped);
    }

    @Override
    public void operation() {
        super.operation();       // delegate to wrapped object
        addExtraBehavior();      // add new behavior
    }

    private void addExtraBehavior() {
        System.out.println("+ Extra Feature");
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 4 Hands-On: Shapes + Red Border Decorator",
                "problem": "We have a system that draws geometric shapes (Circle, Rectangle). Shapes can be drawn normally or with extra features like a Red border.",
                "code": """// 1. Shape.java (Component Interface)
public interface Shape {
    void draw();
}

// 2. Concrete Components
public class Circle implements Shape {
    @Override
    public void draw() {
        System.out.println("Shape: Circle");
    }
}

public class Rectangle implements Shape {
    @Override
    public void draw() {
        System.out.println("Shape: Rectangle");
    }
}

// 3. ShapeDecorator.java (Abstract Decorator)
public abstract class ShapeDecorator implements Shape {
    protected Shape decoratedShape;

    public ShapeDecorator(Shape decoratedShape) {
        this.decoratedShape = decoratedShape;
    }

    @Override
    public void draw() {
        decoratedShape.draw();
    }
}

// 4. RedShapeDecorator.java (Concrete Decorator)
public class RedShapeDecorator extends ShapeDecorator {
    public RedShapeDecorator(Shape decoratedShape) {
        super(decoratedShape);
    }

    @Override
    public void draw() {
        decoratedShape.draw();
        setRedBorder(decoratedShape);
    }

    private void setRedBorder(Shape decoratedShape) {
        System.out.println("Border Color: Red");
    }
}

// 5. DecoratorPatternDemo.java (Client)
public class DecoratorPatternDemo {
    public static void main(String[] args) {
        Shape circle = new Circle();
        Shape redCircle = new RedShapeDecorator(new Circle());
        Shape redRectangle = new RedShapeDecorator(new Rectangle());

        System.out.println("Circle with normal border");
        circle.draw();

        System.out.println("\\nCircle of red border");
        redCircle.draw();

        System.out.println("\\nRectangle of red border");
        redRectangle.draw();
    }
}""",
            },
            {
                "title": "Lab 4 Case Study: File Encryption & Compression Wrappers",
                "problem": "A File class reads and writes data. Some files need encryption, compression, or both stacked in any combination without creating subclasses for every pair.",
                "code": """interface File {
    String readData();
    void writeData(String data);
}

class NormalFile implements File {
    public String readData() { return "Data"; }
    public void writeData(String data) { System.out.println("Writing: " + data); }
}

abstract class FileDecorator implements File {
    private File wrappedFile;

    public FileDecorator(File wrappedFile) {
        this.wrappedFile = wrappedFile;
    }

    @Override
    public String readData() { return wrappedFile.readData(); }

    @Override
    public void writeData(String data) { wrappedFile.writeData(data); }
}

class EncryptionDecorator extends FileDecorator {
    public EncryptionDecorator(File wrappedFile) { super(wrappedFile); }
    @Override
    public void writeData(String data) {
        System.out.println("Encrypted data");
        super.writeData(data);
    }
    @Override
    public String readData() {
        String d = super.readData();
        System.out.println("Decrypted data");
        return d;
    }
}

class CompressionDecorator extends FileDecorator {
    public CompressionDecorator(File wrappedFile) { super(wrappedFile); }
    @Override
    public void writeData(String data) {
        System.out.println("Compressed data");
        super.writeData(data);
    }
    @Override
    public String readData() {
        String d = super.readData();
        System.out.println("Uncompressed data");
        return d;
    }
}

// Usage: stack multiple decorators!
// File file = new CompressionDecorator(new EncryptionDecorator(new NormalFile()));""",
            },
        ],
        "flashcards": [
            {"title": "Decorator Core Formula", "content": "Abstract Decorator BOTH 'implements Component' (IS-A) AND holds 'protected Component wrapped;' (HAS-A)."},
            {"title": "Decorator vs Proxy", "content": "Proxy manages its service object lifecycle on its own & keeps the same interface. Decorator composition is controlled by the client to enhance behavior."},
            {"title": "Why Not Inheritance?", "content": "Inheritance is static (cannot change an existing object at runtime) and causes subclass explosion for feature combinations."},
        ],
    },
    {
        "id": "facade",
        "lab": 4,
        "name": "Facade Pattern",
        "category": "Structural",
        "icon": "🏛️",
        "color": "violet",
        "tagline": "Provide a single simplified interface ('front face') to hide a complex subsystem of multiple classes.",
        "when_to_spot": [
            "Client must deal with many complex subsystem classes, initialization steps, or ordered method calls.",
            "A single 'keeper / manager / operator / controller' class acts as a simple entry point so the client doesn't know internal subsystem classes.",
            "Real-world analogies: Phone operator for ordering + payment + delivery; HotelKeeper hiding Veg/NonVeg restaurants; ShopKeeper hiding iPhone/Samsung/Blackberry.",
            "Goal is SIMPLIFYING & decoupling client code from a complex library/subsystem (NOT converting an incompatible interface!).",
        ],
        "key_notes": [
            "The word 'Facade' literally means the front face of a building — hiding internal complexity behind a clean exterior.",
            "The Facade instantiates/holds references to subsystem classes and exposes simple high-level methods (e.g., iphoneSale(), getVegMenu()).",
            "Client ONLY talks to the Facade class — never directly initializing every subsystem class.",
            "Facade vs Adapter: Facade creates a NEW simplified interface for a whole subsystem; Adapter wraps ONE existing object to make its incompatible interface match what the client already expects.",
        ],
        "blueprint_steps": [
            "1. Create Subsystem Interface (optional if subsystems are unrelated) and/or Concrete Subsystem classes (e.g., SubsystemA, SubsystemB, SubsystemC).",
            "2. Create the Facade class (e.g., ShopKeeper / HotelKeeper) that holds references to the subsystem objects.",
            "3. In Facade constructor (or methods), instantiate/initialize the subsystem objects.",
            "4. Expose simple, client-friendly methods on the Facade that delegate and coordinate calls to the subsystems.",
            "5. Client instantiates ONLY the Facade and invokes its simple methods.",
        ],
        "skeleton_code": """// 1. Subsystem Interface & Classes
public interface Subsystem {
    void stepOne();
    void stepTwo();
}

public class ServiceA implements Subsystem {
    public void stepOne() { System.out.println("Service A - Step 1"); }
    public void stepTwo() { System.out.println("Service A - Step 2"); }
}

public class ServiceB implements Subsystem {
    public void stepOne() { System.out.println("Service B - Step 1"); }
    public void stepTwo() { System.out.println("Service B - Step 2"); }
}

// 2. Facade Class (Single Simple Entry Point)
public class SystemFacade {
    private Subsystem serviceA;
    private Subsystem serviceB;

    public SystemFacade() {
        this.serviceA = new ServiceA();
        this.serviceB = new ServiceB();
    }

    public void runServiceA() {
        serviceA.stepOne();
        serviceA.stepTwo();
    }

    public void runServiceB() {
        serviceB.stepOne();
        serviceB.stepTwo();
    }
}

// 3. Client talks ONLY to Facade
public class Client {
    public static void main(String[] args) {
        SystemFacade facade = new SystemFacade();
        facade.runServiceA();
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 4 Hands-On: MobileShop + ShopKeeper Facade",
                "problem": "A Mobile shop sells Iphone, Samsung, and Blackberry, each with modelNo() and price(). When a customer needs phone info, the ShopKeeper gives all needed info without the client directly dealing with each phone class.",
                "code": """public interface MobileShop {
    void modelNo();
    void price();
}

public class Iphone implements MobileShop {
    @Override
    public void modelNo() { System.out.println("Iphone 6"); }
    @Override
    public void price() { System.out.println("Rs 65000.00"); }
}

public class Samsung implements MobileShop {
    @Override
    public void modelNo() { System.out.println("Samsung galaxy tab 3"); }
    @Override
    public void price() { System.out.println("Rs 45000.00"); }
}

public class Blackberry implements MobileShop {
    @Override
    public void modelNo() { System.out.println("Blackberry Z10"); }
    @Override
    public void price() { System.out.println("Rs 55000.00"); }
}

// Facade Class
public class ShopKeeper {
    private MobileShop iphone;
    private MobileShop samsung;
    private MobileShop blackberry;

    public ShopKeeper() {
        iphone = new Iphone();
        samsung = new Samsung();
        blackberry = new Blackberry();
    }

    public void iphoneSale() {
        iphone.modelNo();
        iphone.price();
    }

    public void samsungSale() {
        samsung.modelNo();
        samsung.price();
    }

    public void blackberrySale() {
        blackberry.modelNo();
        blackberry.price();
    }
}

// Client
public class FacadePatternClient {
    public static void main(String[] args) {
        ShopKeeper sk = new ShopKeeper();
        sk.iphoneSale();
        sk.samsungSale();
    }
}""",
            },
            {
                "title": "Lab 4 Example: Hotel Restaurants + HotelKeeper Facade",
                "problem": "A hotel has VegRestaurant, NonVegRestaurant, and VegNonBothRestaurant. The client asks HotelKeeper for the desired menu without knowing the internal restaurant classes.",
                "code": """public interface Hotel {
    Menus getMenus();
}

public class VegRestaurant implements Hotel {
    public Menus getMenus() {
        return new VegMenu();
    }
}

public class NonVegRestaurant implements Hotel {
    public Menus getMenus() {
        return new NonVegMenu();
    }
}

public class VegNonBothRestaurant implements Hotel {
    public Menus getMenus() {
        return new Both();
    }
}

// Facade
public class HotelKeeper {
    public VegMenu getVegMenu() {
        VegRestaurant v = new VegRestaurant();
        return (VegMenu) v.getMenus();
    }
    public NonVegMenu getNonVegMenu() {
        NonVegRestaurant nv = new NonVegRestaurant();
        return (NonVegMenu) nv.getMenus();
    }
    public Both getVegNonMenu() {
        VegNonBothRestaurant b = new VegNonBothRestaurant();
        return (Both) b.getMenus();
    }
}

// Client
public class Client {
    public static void main(String[] args) {
        HotelKeeper keeper = new HotelKeeper();
        VegMenu v = keeper.getVegMenu();
        NonVegMenu nv = keeper.getNonVegMenu();
        Both both = keeper.getVegNonMenu();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Facade Core Role", "content": "Provides ONE simple high-level interface to a complex subsystem, decoupling the client from subsystem initialization & details."},
            {"title": "Facade vs Adapter", "content": "Facade simplifies a whole subsystem with a new easy interface. Adapter makes ONE existing incompatible interface match the target interface the client expects."},
            {"title": "Facade Key Clue Words", "content": "'Complex subsystem', 'many moving parts', 'simple interface', 'single entry point', 'ShopKeeper / HotelKeeper / Operator'."},
        ],
    },
    {
        "id": "adapter",
        "lab": 4,
        "name": "Adapter Pattern",
        "category": "Structural",
        "icon": "🔌",
        "color": "amber",
        "tagline": "Convert/translate one incompatible interface into another interface that the client expects.",
        "when_to_spot": [
            "Two classes/systems CANNOT work together because their interfaces are INCOMPATIBLE (mismatched method names, units, or data formats).",
            "Integrating legacy/older equipment or 3rd-party libraries with new code without modifying the existing class.",
            "Real-world analogies: USB-to-Ethernet adapter, Type-C phone with Micro-USB power bank, US MPH speed API adapted to UK km/h.",
            "Trigger words: 'incompatible', 'convert', 'translate', 'legacy', 'existing class doesn't match expected interface'.",
        ],
        "key_notes": [
            "4 Participants: Client, Target Interface (what client expects), Adaptee (existing incompatible class), Adapter (implements Target and wraps Adaptee).",
            "Inside the Target method of Adapter, it translates/converts data or method calls and delegates to the Adaptee object.",
            "Object Adapter (composition, standard in Java): Adapter implements Target and holds a private reference to Adaptee passed via constructor.",
            "Adapter vs Bridge: Adapter fixes incompatibility AFTER classes already exist; Bridge separates abstraction & implementation UPFRONT by design.",
        ],
        "blueprint_steps": [
            "1. Define the Target Interface expected by the client (e.g., IChargerTypeC { void chargeTypeC(); }).",
            "2. Identify the existing Adaptee class with an incompatible method/return format (e.g., ChargerMicroUSB { void chargeMicroUSB(); }).",
            "3. Create the Adapter class that IMPLEMENTS the Target Interface and HOLDS a private reference to the Adaptee (injected via constructor).",
            "4. Override the Target method inside Adapter to translate/convert and call the Adaptee's method.",
            "5. Client uses the Adapter through the Target Interface seamlessly.",
        ],
        "skeleton_code": """// 1. Target Interface (what the Client expects)
public interface Target {
    void request();
}

// 2. Adaptee (existing class with incompatible interface)
public class Adaptee {
    public void specificRequest() {
        System.out.println("Adaptee doing incompatible work");
    }
}

// 3. Adapter (implements Target, wraps Adaptee)
public class Adapter implements Target {
    private Adaptee adaptee;

    public Adapter(Adaptee adaptee) {
        this.adaptee = adaptee;
    }

    @Override
    public void request() {
        // Translate/convert call to Adaptee
        adaptee.specificRequest();
    }
}

// 4. Client
public class Main {
    public static void main(String[] args) {
        Adaptee legacy = new Adaptee();
        Target adapter = new Adapter(legacy);
        adapter.request();
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 4 Hands-On: Type-C Phone + Micro-USB Power Bank",
                "problem": "A new smartphone expects a Type-C charger (IChargerTypeC), but you only have an older Micro-USB power bank (ChargerMicroUSB). Use Adapter so the phone can charge via the power bank.",
                "code": """// Target Interface
public interface IChargerTypeC {
    void chargeTypeC();
}

// Concrete Target
public class ChargerTypeC implements IChargerTypeC {
    @Override
    public void chargeTypeC() {
        System.out.println("Charging using Type C.");
    }
}

// Adaptee (Incompatible existing class)
public class ChargerMicroUSB {
    public void chargeMicroUSB() {
        System.out.println("Charging using Micro USB.");
    }
}

// Adapter Class
public class ChargerAdapter implements IChargerTypeC {
    private ChargerMicroUSB chargerMicroUSB;

    public ChargerAdapter(ChargerMicroUSB chargerMicroUSB) {
        this.chargerMicroUSB = chargerMicroUSB;
    }

    @Override
    public void chargeTypeC() {
        System.out.println("Converting Type C charging to Micro USB charging.");
        chargerMicroUSB.chargeMicroUSB();
    }
}

// Client
public class Main {
    public static void main(String[] args) {
        IChargerTypeC typeCCharger = new ChargerTypeC();
        typeCCharger.chargeTypeC();

        ChargerMicroUSB microUSBCharger = new ChargerMicroUSB();
        IChargerTypeC adapter = new ChargerAdapter(microUSBCharger);
        adapter.chargeTypeC();
    }
}""",
            },
            {
                "title": "Lab 4 Example: Luxury Car Speed Converter (MPH → km/h)",
                "problem": "A US app returns luxury car top speed in MPH via Movable.getSpeed(). A UK client needs the speed in km/h via MovableAdapter.",
                "code": """// Adaptee Interface & Concrete Class (US - MPH)
public interface Movable {
    double getSpeed(); // returns speed in MPH
}

public class BugattiVeyron implements Movable {
    @Override
    public double getSpeed() {
        return 268; // MPH
    }
}

// Target Interface (UK - km/h)
public interface MovableAdapter {
    double getSpeed(); // returns speed in KM/H
}

// Adapter Implementation
public class MovableAdapterImpl implements MovableAdapter {
    private Movable luxuryCars;

    public MovableAdapterImpl(Movable luxuryCars) {
        this.luxuryCars = luxuryCars;
    }

    @Override
    public double getSpeed() {
        return convertMPHtoKMPH(luxuryCars.getSpeed());
    }

    private double convertMPHtoKMPH(double mph) {
        return mph * 1.60934;
    }
}

// Usage:
// Movable bugatti = new BugattiVeyron();
// MovableAdapter ukAdapter = new MovableAdapterImpl(bugatti);
// ukAdapter.getSpeed(); // 431.30312 km/h""",
            },
        ],
        "flashcards": [
            {"title": "Adapter Core Structure", "content": "Adapter IMPLEMENTS the Target interface (what Client wants) and HOLDS a reference to the Adaptee (the incompatible class)."},
            {"title": "Adapter Key Clue Words", "content": "'Incompatible interfaces', 'legacy system', 'older equipment', 'convert MPH to km/h', 'Type-C to Micro-USB', '3rd-party format mismatch'."},
            {"title": "Adapter vs Decorator", "content": "Decorator keeps the SAME interface and ADDS behavior. Adapter CHANGES/TRANSLATES one interface into a DIFFERENT compatible interface."},
        ],
    },
]
