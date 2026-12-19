# data_lab2_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 2: SOLID Principles, Singleton & Prototype

LAB2_PATTERNS = [
    {
        "id": "solid_principles",
        "lab": 2,
        "name": "SOLID Principles",
        "category": "Foundation",
        "icon": "🧱",
        "color": "amber",
        "tagline": "Five OO design principles (SRP, OCP, LSP, ISP, DIP) that keep software flexible, testable, and closed to risky edits.",
        "when_to_spot": [
            "SRP (Single Responsibility): A class mixes unrelated jobs (e.g., UI input + validation + network fetch, or order + discount + email) -> split into one class per responsibility.",
            "OCP (Open/Closed): Giant `if/else` or `switch` on type (`if (type.equals(\"Regular\"))`) requiring edits for every new type -> introduce an interface + polymorphism.",
            "LSP (Liskov Substitution): A subclass overrides a parent method and throws `UnsupportedOperationException` (`ReadOnlyDocument.save()`) -> redesign hierarchy so base class has only common behavior.",
            "ISP (Interface Segregation): Fat interface forces `SimplePrinter` to implement `scan()`/`fax()` with exceptions -> split into small interfaces (`Printable`, `Scannable`, `Faxable`).",
            "DIP (Dependency Inversion): High-level `UserService` or `OrderProcessor` does `new EmailService()` directly -> depend on an abstraction (`Notifier`) injected via constructor.",
        ],
        "key_notes": [
            "SRP: 'One class, one reason to change.' Makes each class independently testable and reusable.",
            "OCP: 'Open for extension, closed for modification.' Add new shapes/discounts by adding new classes, not editing existing `if/else` blocks.",
            "LSP: Subtypes must be substitutable for base types without breaking client assumptions (`WritableDocument extends ReadOnlyDocument`, not vice-versa).",
            "ISP: Clients should never be forced to depend on methods they do not use.",
            "DIP: Both high-level business logic and low-level details (email, DB, disk) must depend on abstractions (interfaces).",
        ],
        "blueprint_steps": [
            "1. Spot SRP violations: separate distinct concerns (processing vs discount vs notification) into separate classes.",
            "2. Spot OCP violations: replace type-checking `if/else` chains with an interface (e.g., `DiscountStrategy`, `Shape`).",
            "3. Spot LSP violations: ensure no subclass breaks base-class contracts or throws `UnsupportedOperationException`.",
            "4. Spot ISP violations: split bloated interfaces into focused role interfaces (`Printable`, `Scannable`, `Faxable`).",
            "5. Spot DIP violations: remove `new ConcreteService()` inside high-level classes; inject interface abstractions via constructor.",
        ],
        "skeleton_code": """// OCP + DIP + SRP Refactored OrderProcessor (Lab 2 Hands-On)
public interface DiscountStrategy {
    double applyDiscount(double orderAmount);
}

public interface NotificationService {
    void send(String message);
}

public class OrderProcessor {
    private final DiscountStrategy discountStrategy;       // DIP
    private final NotificationService notificationService; // DIP

    public OrderProcessor(DiscountStrategy d, NotificationService n) {
        this.discountStrategy = d;
        this.notificationService = n;
    }

    public void processOrder(double orderAmount) {
        double finalAmount = discountStrategy.applyDiscount(orderAmount); // OCP
        notificationService.send("Order placed. Final: " + finalAmount);
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 2 Hands-On: Refactoring OrderProcessor (SRP + OCP + DIP)",
                "problem": "`OrderProcessor.processOrder(customerType, orderAmount)` handles order processing, `if/else` discounts for Regular/Premium, and directly instantiates `new EmailNotification()`. Identify the 3 SOLID violations and refactor.",
                "code": """public interface DiscountStrategy {
    double applyDiscount(double orderAmount);
}

public class RegularCustomerDiscount implements DiscountStrategy {
    @Override
    public double applyDiscount(double orderAmount) {
        return orderAmount - (orderAmount * 0.10);
    }
}

public class PremiumCustomerDiscount implements DiscountStrategy {
    @Override
    public double applyDiscount(double orderAmount) {
        return orderAmount - (orderAmount * 0.20);
    }
}

public interface NotificationService {
    void send(String message);
}

public class EmailNotification implements NotificationService {
    @Override
    public void send(String message) {
        System.out.println("Sending email: " + message);
    }
}

public class OrderProcessor {
    private DiscountStrategy discountStrategy;
    private NotificationService notificationService;

    public OrderProcessor(DiscountStrategy discountStrategy, NotificationService notificationService) {
        this.discountStrategy = discountStrategy;
        this.notificationService = notificationService;
    }

    public void processOrder(double orderAmount) {
        System.out.println("Processing order of amount: " + orderAmount);
        double discountedAmount = discountStrategy.applyDiscount(orderAmount);
        notificationService.send("Order placed. Final order amount: " + discountedAmount);
    }
}""",
            },
            {
                "title": "Lab 2 Slides 20 & 25: Fixing LSP (Documents) & ISP (Printers)",
                "problem": "Fix `ReadOnlyDocument extends Document` throwing on `save()` (LSP) and `SimplePrinter implements Printer` throwing on `scan()`/`fax()` (ISP).",
                "code": """// LSP Fix: ReadOnlyDocument is the base; WritableDocument extends it
class ReadOnlyDocument {
    public void open() { System.out.println("Opening document..."); }
}

class WritableDocument extends ReadOnlyDocument {
    public void save() { System.out.println("Saving document..."); }
}

// ISP Fix: Split fat Printer interface into focused capabilities
interface Printable { void print(String doc); }
interface Scannable { void scan(String doc); }
interface Faxable   { void fax(String doc); }

class SimplePrinter implements Printable {
    public void print(String doc) { System.out.println("Printing: " + doc); }
}

class MultiFunctionPrinter implements Printable, Scannable, Faxable {
    public void print(String doc) { System.out.println("Printing: " + doc); }
    public void scan(String doc)  { System.out.println("Scanning: " + doc); }
    public void fax(String doc)   { System.out.println("Faxing: " + doc); }
}""",
            },
        ],
        "flashcards": [
            {"title": "S-O-L-I-D Acronym", "content": "S: Single Responsibility | O: Open/Closed | L: Liskov Substitution | I: Interface Segregation | D: Dependency Inversion."},
            {"title": "LSP Violation Tell-Tale Sign", "content": "A subclass overrides a method just to throw `UnsupportedOperationException` or return null, forcing callers to do `instanceof` checks."},
            {"title": "DIP Core Rule", "content": "High-level modules should not depend on low-level modules; BOTH should depend on abstractions (interfaces injected via constructor/setter)."},
        ],
    },
    {
        "id": "singleton",
        "lab": 2,
        "name": "Singleton Pattern",
        "category": "Creational",
        "icon": "1️⃣",
        "color": "cyan",
        "tagline": "Ensure a class has ONLY ONE instance throughout the application's lifetime and provide a single global point of access to it.",
        "when_to_spot": [
            "System must allow ONLY ONE instance of a resource (e.g., Accountant user, Logger, Database connection pool, Config manager, Sun in a solar system).",
            "Calling `new MyClass()` from outside must cause a compile-time error.",
            "Clients access the sole object via a `public static getInstance()` method.",
            "Trigger words: 'only one instance', 'global point of access', 'shared single object', 'prevent new keyword'.",
        ],
        "key_notes": [
            "3 Mandatory Ingredients: (1) `private static` instance field, (2) `private` constructor, (3) `public static getInstance()` accessor.",
            "Eager Instantiation: `private static SingleObject instance = new SingleObject();` (created at class loading).",
            "Lazy Instantiation: `if (instance == null) { instance = new SingleObject(); }` inside `getInstance()` (created on first demand).",
            "GoF Classification: Creational Pattern (along with Factory Method, Abstract Factory, Prototype, Builder — 5 GoF Creational patterns total).",
        ],
        "blueprint_steps": [
            "1. Declare `private static ClassName instance;` inside the class.",
            "2. Make ALL constructors `private` so no external class can call `new ClassName()`.",
            "3. Provide `public static ClassName getInstance()` that lazily creates `instance` if `null` and returns it.",
            "4. Client obtains the sole object via `ClassName.getInstance()` and verifies `obj1 == obj2` is `true`.",
        ],
        "skeleton_code": """// Lazy Instantiation Singleton
public class Singleton {
    // 1. Private static sole instance
    private static Singleton instance;

    // 2. Private constructor prevents external `new Singleton()`
    private Singleton() {}

    // 3. Public static global access point (lazy init)
    public static Singleton getInstance() {
        if (instance == null) {
            instance = new Singleton();
        }
        return instance;
    }

    public void doWork() {
        System.out.println("Using sole instance");
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 2 Slides 61–62: Eager vs Lazy SingleObject",
                "problem": "Prevent callers from doing `new SingleObject()` and expose a single shared instance via `SingleObject.getInstance()`.",
                "code": """public class SingleObject {
    // Lazy instantiation (for Eager: = new SingleObject();)
    private static SingleObject instance;

    private SingleObject() {}

    public static SingleObject getInstance() {
        if (instance == null) {
            instance = new SingleObject();
        }
        return instance;
    }

    public void showMessage() {
        System.out.println("Hello World!");
    }
}

public class SingletonPatternDemo {
    public static void main(String[] args) {
        // SingleObject obj = new SingleObject(); // Compile Error: constructor is private
        SingleObject object = SingleObject.getInstance();
        object.showMessage();
    }
}""",
            },
            {
                "title": "Lab 2 Slide 65 Hands-On: Accountant Sole User",
                "problem": "Create an `Accountant` user with `firstName`, `lastName`, `salary`, and `info()`. The system has ONLY ONE accountant user. Fetch instance twice in `main()` and print info.",
                "code": """public class Accountant {
    private static Accountant instance;
    private String firstName;
    private String lastName;
    private double salary;

    private Accountant(String firstName, String lastName, double salary) {
        this.firstName = firstName;
        this.lastName = lastName;
        this.salary = salary;
    }

    public static Accountant getInstance() {
        if (instance == null) {
            instance = new Accountant("Ahmed", "Hassan", 15000.0);
        }
        return instance;
    }

    public void info() {
        System.out.println("Accountant: " + firstName + " " + lastName + " | Salary: " + salary);
    }
}

public class Main {
    public static void main(String[] args) {
        Accountant a1 = Accountant.getInstance();
        a1.info();

        Accountant a2 = Accountant.getInstance();
        a2.info();
        System.out.println("Same instance? " + (a1 == a2)); // true
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Singleton 3 Mandatory Parts", "content": "1) `private static` instance variable, 2) `private` constructor, 3) `public static getInstance()` method."},
            {"title": "Eager vs Lazy Initialization", "content": "Eager creates the instance immediately at field declaration (`= new SingleObject()`). Lazy initializes inside `getInstance()` only `if (instance == null)`."},
            {"title": "Why Not Just a Global Variable?", "content": "A global variable makes an object accessible, but it does NOT stop anyone from calling `new` and creating multiple duplicate instances."},
        ],
    },
    {
        "id": "prototype",
        "lab": 2,
        "name": "Prototype Pattern",
        "category": "Creational",
        "icon": "🧬",
        "color": "emerald",
        "tagline": "Create new objects by cloning pre-configured existing prototype instances (via `Cloneable` + a `Registry`) instead of building from scratch.",
        "when_to_spot": [
            "Creating an object from scratch is expensive, slow, or requires copying private fields not accessible from outside.",
            "System keeps a `Registry` (e.g., `HashMap<String, Prototype>`) of pre-initialized templates like `Laptop`, `Tablet`, `T-Shirt`, `Denim`.",
            "Client calls `registry.getClone(\"Laptop\")` and only tweaks a couple of fields (e.g., `setManufacturer(\"Lenovo\")`, `setQuantity(2)`).",
            "Trigger words: 'clone existing object', 'Cloneable', 'Registry', 'copy without depending on concrete class'.",
        ],
        "key_notes": [
            "In Java, prototype classes `implements Cloneable` (from `java.lang`) and override `public Object clone() throws CloneNotSupportedException { return super.clone(); }`.",
            "If a class does NOT implement `Cloneable`, calling `super.clone()` throws `CloneNotSupportedException`.",
            "A `Registry` stores prototype instances in a `HashMap<String, Device>` and returns `(Device) registry.get(key).clone()`.",
            "Watch out for Shallow vs Deep Copy when fields contain mutable objects (nested lists/references).",
        ],
        "blueprint_steps": [
            "1. Create base abstract class (or interface) implementing `Cloneable` with shared `private` fields, getters/setters, and `clone()` calling `super.clone()`.",
            "2. Create Concrete Prototype subclasses (`Laptop extends Device`, `Tablet extends Device`) adding specific fields and overriding `clone()`.",
            "3. Create a `Registry` class with `HashMap<String, BaseType>` initialized with default prototype instances and a `getClone(String key)` method.",
            "4. Client asks `Registry` for clones, customizes only the changed fields, and uses them without `new`.",
        ],
        "skeleton_code": """import java.util.HashMap;

abstract class BasePrototype implements Cloneable {
    private String name;
    public BasePrototype(String name) { this.name = name; }
    public void setName(String name) { this.name = name; }

    @Override
    public Object clone() throws CloneNotSupportedException {
        return super.clone();
    }
}

class PrototypeRegistry {
    private HashMap<String, BasePrototype> registry = new HashMap<>();

    public void register(String key, BasePrototype proto) {
        registry.put(key, proto);
    }

    public BasePrototype getClone(String key) {
        try {
            return (BasePrototype) registry.get(key).clone();
        } catch (CloneNotSupportedException e) {
            e.printStackTrace();
            return null;
        }
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 2 Slides 77–85 Hands-On: Electronic Devices Store (Device + Laptop + Tablet + Registry)",
                "problem": "Create a Prototype-based store for `Laptop` and `Tablet` devices (`Device implements Cloneable`) with private attributes (`manufacturer`, `screenSize`, `ram`, `operatingSystem`, `capacity`, `price`, `quantity`), `displayCharacteristics()`, `showTotalPrice()`, and a `Registry`. Clone Laptop (set manufacturer Lenovo) and Tablet (set quantity 2).",
                "code": """import java.util.HashMap;

public abstract class Device implements Cloneable {
    private String manufacturer;
    private String screenSize;
    private String ram;
    private String operatingSystem;
    private String capacity;
    private float price;
    private int quantity = 1;

    public Device(String manufacturer, String screenSize, String ram,
                  String operatingSystem, String capacity, float price) {
        this.manufacturer = manufacturer;
        this.screenSize = screenSize;
        this.ram = ram;
        this.operatingSystem = operatingSystem;
        this.capacity = capacity;
        this.price = price;
    }

    public void setManufacturer(String manufacturer) { this.manufacturer = manufacturer; }
    public void setQuantity(int quantity) { this.quantity = quantity; }
    public void showTotalPrice() {
        System.out.println("Total Price: " + (price * quantity));
    }

    public void displayCharacteristics() {
        System.out.println("Manufacturer: " + manufacturer);
        System.out.println("Screen size: " + screenSize);
        System.out.println("RAM: " + ram);
        System.out.println("OS: " + operatingSystem);
        System.out.println("Capacity: " + capacity);
        System.out.println("Price: " + price);
    }

    @Override
    public Object clone() throws CloneNotSupportedException {
        return super.clone();
    }
}

public class Laptop extends Device {
    private String keyboardType;

    public Laptop(String manufacturer, String screenSize, String ram,
                  String operatingSystem, String capacity, float price, String keyboardType) {
        super(manufacturer, screenSize, ram, operatingSystem, capacity, price);
        this.keyboardType = keyboardType;
    }

    @Override
    public void displayCharacteristics() {
        super.displayCharacteristics();
        System.out.println("Keyboard type: " + keyboardType);
    }

    @Override
    public Object clone() throws CloneNotSupportedException {
        return super.clone();
    }
}

public class Tablet extends Device {
    public Tablet(String manufacturer, String screenSize, String ram,
                  String operatingSystem, String capacity, float price) {
        super(manufacturer, screenSize, ram, operatingSystem, capacity, price);
    }

    @Override
    public Object clone() throws CloneNotSupportedException {
        return super.clone();
    }
}

public class Registry {
    private HashMap<String, Device> registry;

    public Registry() {
        registry = new HashMap<>();
        initialize();
    }

    public void initialize() {
        registry.put("Laptop", new Laptop("Dell", "15 inch", "8 GB", "Windows", "1 TB", 33500, "Traditional"));
        registry.put("Tablet", new Tablet("Samsung", "10 inch", "4 GB", "Android", "64 GB", 10000));
    }

    public Device getClone(String objName) {
        Object clone = null;
        try {
            clone = registry.get(objName).clone();
        } catch (CloneNotSupportedException ex) {
            ex.printStackTrace();
        }
        return (Device) clone;
    }
}

public class Client {
    public static void main(String[] args) {
        Registry r = new Registry();

        Device d1 = r.getClone("Laptop");
        d1.setManufacturer("Lenovo");
        d1.setQuantity(1);
        d1.displayCharacteristics();
        d1.showTotalPrice();

        Device d2 = r.getClone("Tablet");
        d2.setQuantity(2);
        d2.displayCharacteristics();
        d2.showTotalPrice();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Cloneable & CloneNotSupportedException", "content": "In Java, a Prototype must implement `java.lang.Cloneable`; otherwise calling `super.clone()` throws `CloneNotSupportedException`."},
            {"title": "Role of Prototype Registry", "content": "A `Registry` holds pre-built prototype instances in a `HashMap<String, Prototype>` and returns cloned copies via `getClone(key)`."},
            {"title": "Why Use Prototype?", "content": "Copies existing objects (even with `private` fields) without tightly coupling client code to concrete classes or repeating expensive initialization."},
        ],
    },
]
