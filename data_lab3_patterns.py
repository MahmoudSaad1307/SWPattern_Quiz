# data_lab3_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 3: Factory Method, Abstract Factory, Builder & Proxy

LAB3_PATTERNS = [
    {
        "id": "factory_method",
        "lab": 3,
        "name": "Factory Method",
        "category": "Creational",
        "icon": "🏭",
        "color": "cyan",
        "tagline": "Define an interface/method for creating an object, but let subclasses decide which concrete class to instantiate (Virtual Constructor).",
        "when_to_spot": [
            "Scattered `if (type == 1) new Type1() else if (type == 2) new Type2()` creation logic tightly couples client code to concrete classes.",
            "Simple Factory: move object creation into a dedicated `XFactory.createX(String type)` class.",
            "Factory Method: a base creator (`User`) defines `createNotification(...)` and a subclass (`VIPUser`) overrides it to produce specialized products (`VIPEmailNotification`).",
            "Trigger words: 'Virtual Constructor', 'subclasses decide which class to instantiate', 'hide creation logic', 'FileFactory'.",
        ],
        "key_notes": [
            "Simple Factory centralizes `new` in one helper factory class; Factory Method uses inheritance (`@Override createProduct()`) so creator subclasses decide the concrete product.",
            "Promotes loose coupling: client interacts only with the abstract Product (`Notification` or `File`), never concrete classes.",
            "Also known as Virtual Constructor (Lab 3 Slide 7).",
            "Factory Method creates ONE product type; Abstract Factory creates FAMILIES of related products.",
        ],
        "blueprint_steps": [
            "1. Define the Product interface or abstract class (e.g., `abstract class Notification { abstract void send(); }`).",
            "2. Implement Concrete Products (`EmailNotification`, `SMSNotification`, `VIPEmailNotification`).",
            "3. Simple Factory: create `Factory.create(String type)` returning the abstract Product. Factory Method: put `createProduct(...)` on Creator (`User`) and `@Override` it in subclass (`VIPUser`).",
            "4. Client calls the factory method and works solely with the Product abstraction.",
        ],
        "skeleton_code": """// Product Hierarchy
abstract class Product {
    public abstract void use();
}
class ConcreteProductA extends Product { public void use() { System.out.println("Product A"); } }
class ConcreteProductB extends Product { public void use() { System.out.println("Product B"); } }

// Creator with Factory Method
abstract class Creator {
    public abstract Product createProduct();

    public void doWork() {
        Product p = createProduct();
        p.use();
    }
}

class ConcreteCreatorA extends Creator {
    @Override public Product createProduct() { return new ConcreteProductA(); }
}""",
        "slide_examples": [
            {
                "title": "Lab 3 Slides 9–17: Notification Factory & VIPUser Factory Method",
                "problem": "`User` sends Email or SMS notifications on `placeOrder()`. When `VIPUser` is added with `VIPEmailNotification` and `VIPSMSNotification`, use Factory Method by letting `VIPUser` override `createNotification()`.",
                "code": """abstract class Notification {
    private String message;
    public Notification(String message) { this.message = message; }
    public void encryptMessage() { System.out.println("Message Encrypted"); }
    abstract void send();
}

class EmailNotification extends Notification {
    public EmailNotification(String message) { super(message); }
    @Override void send() { System.out.println("Sent by email"); }
}

class SMSNotification extends Notification {
    public SMSNotification(String message) { super(message); }
    @Override void send() { System.out.println("Sent by sms"); }
}

class VIPEmailNotification extends Notification {
    public VIPEmailNotification(String message) { super(message); }
    @Override void send() { System.out.println("Sent by VIP email + special offer"); }
}

class VIPSMSNotification extends Notification {
    public VIPSMSNotification(String message) { super(message); }
    @Override void send() { System.out.println("Sent by VIP sms + special offer"); }
}

class User {
    String notificationType;
    public User(String notificationType) { this.notificationType = notificationType; }

    public Notification createNotification(String notificationType, String message) {
        if (notificationType.equals("Email")) return new EmailNotification(message);
        else if (notificationType.equals("SMS")) return new SMSNotification(message);
        throw new IllegalArgumentException();
    }

    public void placeOrder() {
        Notification notification = createNotification(notificationType, "Order Placed");
        notification.encryptMessage();
        notification.send();
    }
}

class VIPUser extends User {
    public VIPUser(String notificationType) { super(notificationType); }

    @Override
    public Notification createNotification(String notificationType, String message) {
        if (notificationType.equals("Email")) return new VIPEmailNotification(message);
        else if (notificationType.equals("SMS")) return new VIPSMSNotification(message);
        throw new IllegalArgumentException();
    }
}""",
            },
            {
                "title": "Lab 3 Slide 22 Hands-On: File Factory (PDF & Word)",
                "problem": "Create an abstract `File` with `open(String fileLocation)` and `delete()`, concrete `PDFFile` and `WordFile`, and a `FileFactory` returning the right `File` given a String type.",
                "code": """abstract class File {
    public abstract void open(String fileLocation);
    public abstract void delete();
}

class PDFFile extends File {
    @Override public void open(String loc) { System.out.println("Opening PDF at " + loc); }
    @Override public void delete() { System.out.println("Deleting PDF file"); }
}

class WordFile extends File {
    @Override public void open(String loc) { System.out.println("Opening Word doc at " + loc); }
    @Override public void delete() { System.out.println("Deleting Word file"); }
}

class FileFactory {
    public File createFile(String type) {
        if ("PDF".equalsIgnoreCase(type)) return new PDFFile();
        if ("Word".equalsIgnoreCase(type)) return new WordFile();
        throw new IllegalArgumentException("Unknown file type: " + type);
    }
}

public class Main {
    public static void main(String[] args) {
        FileFactory factory = new FileFactory();
        File pdf = factory.createFile("PDF");
        File word = factory.createFile("Word");
        pdf.open("report.pdf");
        word.open("notes.docx");
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Factory Method Intent", "content": "Define an interface/method for creating an object, letting subclasses decide which class to instantiate (also called Virtual Constructor)."},
            {"title": "Simple Factory vs Factory Method", "content": "Simple Factory puts `if/else` creation inside a standalone Factory class. Factory Method defines a creator method in a base class and lets subclasses override it."},
            {"title": "Main Drawback of Factory Method", "content": "Code can become more complicated because you must introduce extra subclasses for creators and products."},
        ],
    },
    {
        "id": "abstract_factory",
        "lab": 3,
        "name": "Abstract Factory",
        "category": "Creational",
        "icon": "🏢",
        "color": "violet",
        "tagline": "Provide a common factory interface to create FAMILIES of related/dependent products without specifying their concrete classes.",
        "when_to_spot": [
            "Multiple product types belong to matching families (e.g., Windows UI = `WindowsButton` + `WindowsCheckbox`; macOS UI = `MacButton` + `MacCheckbox`).",
            "Must guarantee consistency: never accidentally mix a Windows button with a macOS checkbox.",
            "Switching an entire family (Windows -> Mac -> Linux) should only require swapping the concrete factory passed to the client.",
            "Trigger words: 'families of related objects', 'product consistency', 'GUIFactory', 'cross-platform UI themes'.",
        ],
        "key_notes": [
            "5 Participants: Abstract Factory (`GUIFactory`), Concrete Factory (`WindowsFactory`, `MacFactory`), Abstract Product (`Button`, `Checkbox`), Concrete Product (`WindowsButton`, `MacCheckbox`), Client (`Application`).",
            "Key Advantage: Easy family switching + product consistency + Open/Closed for adding new families.",
            "Key Disadvantage: Difficult to add a NEW product type (e.g., `TextField`) because you must update `GUIFactory` and EVERY concrete factory!",
            "Factory Method creates ONE product; Abstract Factory coordinates a FAMILY of related products.",
        ],
        "blueprint_steps": [
            "1. Define Abstract Product interfaces for each product kind (`interface Button`, `interface Checkbox`).",
            "2. Create Concrete Products for each family (`WindowsButton`/`WindowsCheckbox`, `MacButton`/`MacCheckbox`).",
            "3. Define the Abstract Factory interface declaring one creation method per product (`Button createButton(); Checkbox createCheckbox();`).",
            "4. Implement Concrete Factories (`WindowsFactory`, `MacFactory`) returning matching concrete products.",
            "5. Client (`Application`) receives a `GUIFactory` and interacts only with `GUIFactory`, `Button`, and `Checkbox`.",
        ],
        "skeleton_code": """// 1. Abstract Products
interface Button { void render(); }
interface Checkbox { void render(); }

// 2. Abstract Factory
interface GUIFactory {
    Button createButton();
    Checkbox createCheckbox();
}

// 3. Concrete Factory (Family 1)
class WindowsFactory implements GUIFactory {
    public Button createButton() { return new WindowsButton(); }
    public Checkbox createCheckbox() { return new WindowsCheckbox(); }
}

// 4. Client depends ONLY on abstractions
class Application {
    private final Button button;
    private final Checkbox checkbox;
    public Application(GUIFactory factory) {
        this.button = factory.createButton();
        this.checkbox = factory.createCheckbox();
    }
    public void render() { button.render(); checkbox.render(); }
}""",
        "slide_examples": [
            {
                "title": "Lab 3 Slides 29–35: Cross-Platform GUIFactory (Windows vs macOS)",
                "problem": "Build a desktop app supporting Windows and macOS UI families (`Button` and `Checkbox`) so `Application` never instantiates concrete UI classes or mixes families.",
                "code": """import java.util.Locale;

// 1. Abstract Products
interface Button { void render(); }
interface Checkbox { void render(); }

// 2. Concrete Windows Products
class WindowsButton implements Button {
    @Override public void render() { System.out.println("Rendering Windows Button"); }
}
class WindowsCheckbox implements Checkbox {
    @Override public void render() { System.out.println("Rendering Windows Checkbox"); }
}

// 3. Concrete Mac Products
class MacButton implements Button {
    @Override public void render() { System.out.println("Rendering Mac Button"); }
}
class MacCheckbox implements Checkbox {
    @Override public void render() { System.out.println("Rendering Mac Checkbox"); }
}

// 4. Abstract Factory
interface GUIFactory {
    Button createButton();
    Checkbox createCheckbox();
}

// 5. Concrete Factories
class WindowsFactory implements GUIFactory {
    @Override public Button createButton() { return new WindowsButton(); }
    @Override public Checkbox createCheckbox() { return new WindowsCheckbox(); }
}
class MacFactory implements GUIFactory {
    @Override public Button createButton() { return new MacButton(); }
    @Override public Checkbox createCheckbox() { return new MacCheckbox(); }
}

// 6. Client
class Application {
    private final Button button;
    private final Checkbox checkbox;

    public Application(GUIFactory factory) {
        button = factory.createButton();
        checkbox = factory.createCheckbox();
    }

    public void render() {
        button.render();
        checkbox.render();
    }
}

public class Main {
    public static void main(String[] args) {
        String os = args.length > 0 ? args[0].toLowerCase(Locale.ROOT) : "windows";
        GUIFactory factory;
        if (os.equals("windows")) factory = new WindowsFactory();
        else if (os.equals("mac")) factory = new MacFactory();
        else throw new IllegalArgumentException("Unsupported OS: " + os);

        Application app = new Application(factory);
        app.render();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Factory Method vs Abstract Factory", "content": "Factory Method creates ONE product via an overridden method. Abstract Factory creates an entire FAMILY of related products (e.g., Button + Checkbox) that must match."},
            {"title": "Abstract Factory's Hardest Change", "content": "Adding a new family (e.g., `LinuxFactory`) is easy (OCP). Adding a new product type (e.g., `TextField`) is hard — you must edit `GUIFactory` and EVERY concrete factory!"},
            {"title": "Product Consistency Guarantee", "content": "Because a single factory creates all components for an OS/theme, you can never accidentally mix a WindowsButton with a MacCheckbox."},
        ],
    },
    {
        "id": "builder",
        "lab": 3,
        "name": "Builder Pattern",
        "category": "Creational",
        "icon": "👷",
        "color": "amber",
        "tagline": "Separate the step-by-step construction of a complex object from its representation so the same assembly process creates different products.",
        "when_to_spot": [
            "An object has MANY parameters (mandatory + optional) so overloaded constructors become unreadable and error-prone (swapping `sugar` and `butter` of the same type).",
            "Object cannot be produced in one shot — it must be assembled step by step (e.g., `buildDough()`, `buildSauce()`, `buildTopping()`, or `KidsMeal` vs `BigMacMeal`).",
            "A `Director` (like `Waiter`) controls the construction sequence using an abstract `Builder`.",
            "Trigger words: 'step-by-step', 'complex object', 'telescoping/overloaded constructors', 'Director + ConcreteBuilder'.",
        ],
        "key_notes": [
            "4 Participants: Product (`Pizza`/`Meal`), Builder (`abstract class PizzaBuilder`), Concrete Builders (`HawaiianPizzaBuilder`, `SpicyPizzaBuilder`), Director (`Waiter`).",
            "Put common product holder & `getProduct()` in the abstract Builder so subclasses don't duplicate it (Lab 3 Slide 52).",
            "The Director enforces the exact build steps (`createNewPizzaProduct()`, `buildDough()`, `buildSauce()`, `buildTopping()`) and returns the finished product only at the end.",
            "Unlike other creational patterns that construct objects in one shot, Builder builds step by step under the Director's control.",
        ],
        "blueprint_steps": [
            "1. Create the `Product` class (`Pizza`) with private fields and setters.",
            "2. Create `abstract class ProductBuilder` holding `protected Product product;`, `createNewProduct()`, `getProduct()`, and abstract `buildPartX()` steps.",
            "3. Create Concrete Builders (`HawaiianPizzaBuilder`, `SpicyPizzaBuilder`) implementing each `buildPartX()` step.",
            "4. Create `Director` (`Waiter`) holding a `Builder`, a `setBuilder(...)` method, and a `construct()` method calling the steps in order.",
            "5. Client wires a Concrete Builder into the Director, calls `construct()`, and retrieves the finished Product.",
        ],
        "skeleton_code": """class Product {
    private String partA, partB;
    public void setPartA(String a) { partA = a; }
    public void setPartB(String b) { partB = b; }
}

abstract class Builder {
    protected Product product;
    public Product getProduct() { return product; }
    public void createNewProduct() { product = new Product(); }
    public abstract void buildPartA();
    public abstract void buildPartB();
}

class ConcreteBuilder extends Builder {
    public void buildPartA() { product.setPartA("A1"); }
    public void buildPartB() { product.setPartB("B1"); }
}

class Director {
    private Builder builder;
    public void setBuilder(Builder b) { builder = b; }
    public Product getProduct() { return builder.getProduct(); }
    public void construct() {
        builder.createNewProduct();
        builder.buildPartA();
        builder.buildPartB();
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 3 Slides 55–59 Hands-On 2: Pizza Restaurant (PizzaBuilder + Waiter)",
                "problem": "A restaurant delivers `HawaiianPizza` (cross dough, mild sauce, meat+pineapple) and `SpicyPizza` (pan baked dough, hot sauce, pepperoni+salami) assembled step-by-step by a `Waiter` director.",
                "code": """class Pizza {
    private String dough = "";
    private String sauce = "";
    private String topping = "";

    public void setDough(String dough)     { this.dough = dough; }
    public void setSauce(String sauce)     { this.sauce = sauce; }
    public void setTopping(String topping) { this.topping = topping; }
}

abstract class PizzaBuilder {
    protected Pizza pizza;
    public Pizza getPizza() { return pizza; }
    public void createNewPizzaProduct() { pizza = new Pizza(); }

    public abstract void buildDough();
    public abstract void buildSauce();
    public abstract void buildTopping();
}

class HawaiianPizzaBuilder extends PizzaBuilder {
    public void buildDough()   { pizza.setDough("cross"); }
    public void buildSauce()   { pizza.setSauce("mild"); }
    public void buildTopping() { pizza.setTopping("meat+pineapple"); }
}

class SpicyPizzaBuilder extends PizzaBuilder {
    public void buildDough()   { pizza.setDough("pan baked"); }
    public void buildSauce()   { pizza.setSauce("hot"); }
    public void buildTopping() { pizza.setTopping("pepperoni+salami"); }
}

class Waiter {
    private PizzaBuilder pizzaBuilder;
    public void setPizzaBuilder(PizzaBuilder pb) { pizzaBuilder = pb; }
    public Pizza getPizza() { return pizzaBuilder.getPizza(); }

    public void constructPizza() {
        pizzaBuilder.createNewPizzaProduct();
        pizzaBuilder.buildDough();
        pizzaBuilder.buildSauce();
        pizzaBuilder.buildTopping();
    }
}

public class PizzaBuilderDemo {
    public static void main(String[] args) {
        Waiter waiter = new Waiter();
        PizzaBuilder hawaiian = new HawaiianPizzaBuilder();
        waiter.setPizzaBuilder(hawaiian);
        waiter.constructPizza();
        Pizza pizza = waiter.getPizza();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Why Builder Solves Overloaded Constructors", "content": "With many parameters (some optional, some same type like sugar vs butter cups), overloaded constructors are hard to maintain and easy to pass in the wrong order."},
            {"title": "Role of the Director", "content": "The Director (e.g., `Waiter`) defines the step-by-step order of assembly (`create`, `buildDough`, `buildSauce`, `buildTopping`) independent of the concrete representation."},
            {"title": "Where Should `getProduct()` Live?", "content": "In the abstract `Builder` superclass (Lab 3 Slide 52 note) to avoid duplicating it across every Concrete Builder."},
        ],
    },
    {
        "id": "proxy",
        "lab": 3,
        "name": "Proxy Pattern",
        "category": "Structural",
        "icon": "🛡️",
        "color": "rose",
        "tagline": "Provide a substitute/placeholder with the SAME interface as a real service to control access, cache, log, or block requests before reaching the real object.",
        "when_to_spot": [
            "Need access control/filtering before reaching a real service (e.g., `ProxyInternet` blocking banned sites before calling `RealInternet`).",
            "Need lazy initialization or caching for an expensive `Network` download without changing clients.",
            "Proxy implements the SAME interface as the real service AND creates/manages the real service object itself.",
            "Trigger words: 'in place of / on behalf of', 'control access', 'caching / lazy init', 'restricted sites', 'placeholder'.",
        ],
        "key_notes": [
            "3 Participants: Subject Interface (`Internet`), RealSubject (`RealInternet`), Proxy (`ProxyInternet` holding `private Internet internet = new RealInternet()`).",
            "Proxy vs Decorator (Lab 4 Slide 15): Both wrap a service with the same interface, but Proxy manages the real service's lifecycle/access itself, whereas Decorator composition is controlled by the client to stack features.",
            "Benefits: Controls service access transparently, manages lifecycle, works even if service isn't ready yet, obeys Open/Closed Principle.",
            "Liability: Response may be delayed and extra classes are introduced.",
        ],
        "blueprint_steps": [
            "1. Create the common `Subject` interface (`interface Internet { void connectTo(String serverhost) throws Exception; }`).",
            "2. Create `RealSubject` implementing `Subject` with the actual work (`RealInternet`).",
            "3. Create `Proxy` implementing the SAME `Subject` interface and holding a reference to `RealSubject`.",
            "4. Inside Proxy's method, run pre-checks (access control/cache/logging), then delegate to `realSubject` if allowed.",
            "5. Client interacts with `Subject` using the `Proxy` instance transparently.",
        ],
        "skeleton_code": """interface Service {
    void request(String target) throws Exception;
}

class RealService implements Service {
    public void request(String target) {
        System.out.println("RealService handling: " + target);
    }
}

class ServiceProxy implements Service {
    private Service realService = new RealService();

    @Override
    public void request(String target) throws Exception {
        if ("blocked".equalsIgnoreCase(target)) {
            throw new Exception("Access Denied");
        }
        // pre-check / caching / logging before delegating
        realService.request(target);
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 3 Slides 69–71 Hands-On: Internet Access Control Proxy",
                "problem": "Build an `Internet` proxy (`ProxyInternet`) that checks whether `serverhost` is in a `bannedSites` list; if banned throw `Exception(\"Access Denied\")`, otherwise delegate to `RealInternet`.",
                "code": """import java.util.ArrayList;
import java.util.List;

public interface Internet {
    public void connectTo(String serverhost) throws Exception;
}

public class RealInternet implements Internet {
    @Override
    public void connectTo(String serverhost) {
        System.out.println("Connecting to " + serverhost);
    }
}

public class ProxyInternet implements Internet {
    private Internet internet = new RealInternet();
    private static List<String> bannedSites;

    static {
        bannedSites = new ArrayList<String>();
        bannedSites.add("abc.com");
        bannedSites.add("def.com");
        bannedSites.add("ijk.com");
        bannedSites.add("lnm.com");
    }

    @Override
    public void connectTo(String serverhost) throws Exception {
        if (bannedSites.contains(serverhost.toLowerCase())) {
            throw new Exception("Access Denied");
        }
        internet.connectTo(serverhost);
    }
}

public class Client {
    public static void main(String[] args) {
        Internet internet = new ProxyInternet();
        try {
            internet.connectTo("youtube.com");
            internet.connectTo("abc.com");
        } catch (Exception e) {
            System.out.println(e.getMessage());
        }
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Proxy Core Idea", "content": "A substitute/placeholder with the SAME interface as the real service that controls access, caches, or delays creation before delegating."},
            {"title": "Proxy vs Decorator", "content": "Proxy manages its real service object's lifecycle/access on its own. Decorator composition/stacking is controlled by the client to add behaviors."},
            {"title": "Proxy Pattern Classification", "content": "Proxy is a STRUCTURAL design pattern (Lab 3 Slide 60), unlike Factory Method, Abstract Factory, and Builder which are Creational."},
        ],
    },
]
