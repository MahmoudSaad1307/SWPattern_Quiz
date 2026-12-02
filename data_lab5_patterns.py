# data_lab5_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 5: Bridge, Flyweight (Structural) & Strategy (Behavioral)

LAB5_PATTERNS = [
    {
        "id": "bridge",
        "lab": 5,
        "name": "Bridge Pattern",
        "category": "Structural",
        "icon": "🌉",
        "color": "emerald",
        "tagline": "Decouple an Abstraction ('what it is') from its Implementation ('what it does') into two separate hierarchies so both vary independently.",
        "when_to_spot": [
            "A class varies along TWO independent orthogonal dimensions (e.g., Transport [Car, Plane] × Engine [Gas, Electric], or GUI × OS [Windows, Mac], or Remote × Device [TV, Radio]).",
            "Inheritance would cause an M × N Cartesian subclass explosion (GasCar, ElectricCar, GasPlane, ElectricPlane...).",
            "You need to swap the implementation at runtime or add new types in either hierarchy without touching the other.",
            "Trigger words: 'decouple abstraction from implementation', 'two separate hierarchies', 'vary independently'.",
        ],
        "key_notes": [
            "4 Participants: Abstraction (abstract class holding reference to Implementor), Refined Abstraction (subclasses like Car, Plane), Implementor (interface like Engine), Concrete Implementors (GasEngine, ElectricEngine).",
            "Abstraction = what something IS (the entity); Implementation = what something DOES (its behavior).",
            "Because Abstraction holds a reference `protected Engine engine;`, the implementor can be passed at construction or changed at runtime without affecting client code.",
            "Bridge vs Strategy: Bridge is STRUCTURAL and connects TWO full independent class hierarchies (Abstraction hierarchy ↔ Implementor hierarchy). Strategy is BEHAVIORAL and focuses on swapping one algorithm inside a single Context class.",
        ],
        "blueprint_steps": [
            "1. Create the Implementor Interface defining low-level behavior (e.g., interface Engine { void start(); void move(); }).",
            "2. Create Concrete Implementors implementing that interface (e.g., GasEngine, ElectricEngine).",
            "3. Create the Abstract Abstraction class holding a `protected Implementor` reference injected via constructor (the 'bridge' link!).",
            "4. Create Refined Abstraction subclasses extending the Abstraction (e.g., Car, Plane) that delegate work to the implementor reference.",
            "5. Client combines ANY Refined Abstraction with ANY Concrete Implementor: new Car(new GasEngine()).",
        ],
        "skeleton_code": """// 1. Implementor Interface ("What it does")
public interface Implementor {
    void action();
}

// 2. Concrete Implementors
public class ConcreteImplA implements Implementor {
    public void action() { System.out.println("Implementation A"); }
}

public class ConcreteImplB implements Implementor {
    public void action() { System.out.println("Implementation B"); }
}

// 3. Abstraction ("What it is" — holds bridge reference)
public abstract class Abstraction {
    protected Implementor impl;

    public Abstraction(Implementor impl) {
        this.impl = impl;
    }

    public abstract void execute();
}

// 4. Refined Abstractions
public class RefinedA extends Abstraction {
    public RefinedA(Implementor impl) { super(impl); }
    public void execute() {
        impl.action();
        System.out.println("Refined A logic");
    }
}

public class RefinedB extends Abstraction {
    public RefinedB(Implementor impl) { super(impl); }
    public void execute() {
        impl.action();
        System.out.println("Refined B logic");
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 5 Example: Transport (Car, Plane) × Engine (Gas, Electric)",
                "problem": "Transport has subtypes Car and Plane. Each can use either a GasEngine or ElectricEngine. Keep Transport and Engine as two independent hierarchies instead of creating GasCar, ElectricCar, GasPlane, ElectricPlane.",
                "code": """// 1. Implementor Interface
interface Engine {
    void start();
    void move();
}

// 2. Concrete Implementors
class GasEngine implements Engine {
    public void start() { System.out.println("Gas engine started"); }
    public void move()  { System.out.println("Gas engine spinning"); }
}

class ElectricEngine implements Engine {
    public void start() { System.out.println("Electric engine started"); }
    public void move()  { System.out.println("Electric engine spinning"); }
}

// 3. Abstraction (holds reference to Engine = the Bridge)
abstract class Transport {
    protected Engine engine;

    public Transport(Engine engine) {
        this.engine = engine;
        this.engine.start();
    }

    abstract void drive();
}

// 4. Refined Abstractions
class Car extends Transport {
    public Car(Engine engine) { super(engine); }
    public void drive() {
        engine.move();
        System.out.println("Car is being driven.");
    }
}

class Plane extends Transport {
    public Plane(Engine engine) { super(engine); }
    public void drive() {
        engine.move();
        System.out.println("Plane is flying.");
    }
}

// 5. Client
public class Bridge {
    public static void main(String[] args) {
        Engine gasEngine = new GasEngine();
        Engine electricEngine = new ElectricEngine();

        Transport carWithGas = new Car(gasEngine);
        carWithGas.drive();

        Transport planeWithElectric = new Plane(electricEngine);
        planeWithElectric.drive();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Bridge Core Formula", "content": "Decouple Abstraction ('what it is') from Implementation ('what it does') via `protected Implementor impl;` inside `abstract class Abstraction`."},
            {"title": "Bridge Eliminates M × N Explosion", "content": "Instead of M × N subclasses (CarGas, CarElectric, PlaneGas, PlaneElectric), you only write M + N classes!"},
            {"title": "Refined Abstraction vs Concrete Implementor", "content": "Children of Abstraction = Refined Abstractions (Car, Plane). Children of Implementor = Concrete Implementors (GasEngine, ElectricEngine)."},
        ],
    },
    {
        "id": "flyweight",
        "lab": 5,
        "name": "Flyweight Pattern",
        "category": "Structural",
        "icon": "🪶",
        "color": "rose",
        "tagline": "Fit millions of objects into RAM by sharing common Intrinsic State in a cached Factory while keeping unique Extrinsic State separate.",
        "when_to_spot": [
            "System must create HUGE numbers (thousands/millions) of similar objects that consume too much RAM.",
            "Objects contain heavy DUPLICATE/REPEATED data (e.g., tree name/color/texture, character font/size, bullet sprite/mesh).",
            "State can clearly be split into SHARED (Intrinsic) vs UNIQUE per instance (Extrinsic, like x,y coordinates or row,col).",
            "Trigger words: 'millions of objects', 'RAM / memory optimization', 'duplicate data', 'intrinsic vs extrinsic state', 'cache / share objects'.",
        ],
        "key_notes": [
            "INTRINSIC State = shared, immutable, stored INSIDE the Flyweight object (e.g., Character {name, font, size} or TreeType {name, color, texture}).",
            "EXTRINSIC State = unique per object, cannot be shared, stored in the Context object or passed as method parameters (e.g., Character {row, col} or Tree {x, y}).",
            "A Flyweight Factory maintains a `Map<String, Flyweight>` cache: if the requested key exists, return the cached object; otherwise create, put in Map, and return it!",
            "Note on Slide 19 bug to avoid in your exam: make sure your `treeTypes.get(key)` and `treeTypes.put(key, result)` use the EXACT SAME key (e.g., `String key = name + \"_\" + color;`)!",
        ],
        "blueprint_steps": [
            "1. Create the Flyweight class storing ONLY Intrinsic (shared) fields, plus an operation accepting Extrinsic (unique) fields as parameters.",
            "2. Create the Flyweight Factory with a `static Map<String, Flyweight> cache = new HashMap<>()` and a `getFlyweight(...)` method that reuses existing instances.",
            "3. Create the Context class storing Extrinsic (unique) fields + a reference to the shared Flyweight object.",
            "4. Create the Manager/Client class (e.g., Forest) that requests Flyweights from the Factory and creates lightweight Context objects.",
        ],
        "skeleton_code": """import java.util.*;

// 1. Flyweight (holds SHARED Intrinsic state)
class SharedType {
    private String name;
    private String style;

    public SharedType(String name, String style) {
        this.name = name;
        this.style = style;
    }

    // Receives UNIQUE Extrinsic state as parameters
    public void render(int x, int y) {
        System.out.println(name + " [" + style + "] at (" + x + "," + y + ")");
    }
}

// 2. Flyweight Factory (Caches & Reuses SharedType instances)
class TypeFactory {
    private static Map<String, SharedType> cache = new HashMap<>();

    public static SharedType getType(String name, String style) {
        String key = name + "_" + style;
        SharedType result = cache.get(key);
        if (result == null) {
            result = new SharedType(name, style);
            cache.put(key, result);
        }
        return result;
    }
}

// 3. Context Object (holds UNIQUE Extrinsic state + Flyweight reference)
class ContextItem {
    private int x, y;
    private SharedType type;

    public ContextItem(int x, int y, SharedType type) {
        this.x = x;
        this.y = y;
        this.type = type;
    }

    public void render() {
        type.render(x, y);
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 5 Hands-On: Forest with Millions of Trees",
                "problem": "Simulate a forest with millions of trees of different types. Too many Tree objects duplicate (name, color, texture). Share those intrinsic values in TreeType via TreeFactory, while keeping unique (x, y) coordinates in Tree.",
                "code": """import java.util.*;

// 1. Flyweight Class (Intrinsic / Shared State)
class TreeType {
    private String name;
    private String color;

    public TreeType(String name, String color) {
        this.name = name;
        this.color = color;
    }

    public void draw(int x, int y) {
        System.out.println(name + " (" + color + ") tree drawn at " + x + "," + y);
    }
}

// 2. Context Class (Extrinsic / Unique State + Flyweight Reference)
class Tree {
    private int x;
    private int y;
    private TreeType type;

    public Tree(int x, int y, TreeType type) {
        this.x = x;
        this.y = y;
        this.type = type;
    }

    public void draw() {
        type.draw(x, y);
    }
}

// 3. Flyweight Factory (HashMap Cache)
class TreeFactory {
    static Map<String, TreeType> treeTypes = new HashMap<>();

    public static TreeType getTreeType(String name, String color) {
        String key = name + "_" + color;
        TreeType result = treeTypes.get(key);
        if (result == null) {
            result = new TreeType(name, color);
            treeTypes.put(key, result);
        }
        return result;
    }
}

// 4. Forest (Client Manager)
public class Forest {
    private List<Tree> trees = new ArrayList<>();

    public void plantTree(int x, int y, String name, String color) {
        TreeType type = TreeFactory.getTreeType(name, color);
        Tree tree = new Tree(x, y, type);
        trees.add(tree);
    }

    public void drawForest() {
        for (Tree t : trees) t.draw();
    }

    public static void main(String[] args) {
        Forest forest = new Forest();
        forest.plantTree(10, 20, "Oak", "Green");
        forest.plantTree(15, 40, "Oak", "Green"); // reuses same TreeType!
        forest.plantTree(50, 60, "Pine", "DarkGreen");
        forest.drawForest();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Intrinsic vs Extrinsic State", "content": "Intrinsic = SHARED across objects (font, size, name, color, texture) stored inside Flyweight. Extrinsic = UNIQUE per object (row, col, x, y) stored outside."},
            {"title": "Flyweight Factory Pattern", "content": "Always include `static Map<String, Flyweight> cache = new HashMap<>()` that checks `if (result == null)` before creating & putting into the map."},
            {"title": "Flyweight Key Clue Words", "content": "'Millions of objects', 'save RAM / memory', 'duplicate state', 'text editor characters', 'forest of trees', 'game particles/bullets'."},
        ],
    },
    {
        "id": "strategy",
        "lab": 5,
        "name": "Strategy Pattern",
        "category": "Behavioral",
        "icon": "🎯",
        "color": "indigo",
        "tagline": "Define a family of interchangeable algorithms as separate classes and let the client select or switch the algorithm at runtime.",
        "when_to_spot": [
            "There are MULTIPLE algorithms/ways/policies to accomplish the SAME task (e.g., PayPal vs CreditCard payment, BubbleSort vs QuickSort, Car vs Walking vs Transit route, Discount policies).",
            "Client decides which algorithm to use at RUNTIME — avoiding giant `if / else if / switch` blocks inside the Context.",
            "Also called the POLICY Pattern (e.g., Java's `Collections.sort(list, comparator)`).",
            "Trigger words: 'multiple algorithms', 'interchangeable behaviors', 'choose at runtime', 'payment methods', 'policy', 'sorting comparator'.",
        ],
        "key_notes": [
            "ONLY Behavioral Pattern in Labs 4–5! (Behavioral patterns describe how objects interact/communicate.)",
            "Identification (Slide 23): Recognized by a Context method that delegates work to a strategy object (passed as a parameter or swapped via a setter).",
            "Two valid ways Context uses Strategy in Java: (A) Context stores `private Strategy strategy;` with `setStrategy(...)`, OR (B) Context method accepts `Strategy` as a parameter (like `cart.pay(PaymentStrategy paymentMethod)` in Lab 5's ShoppingCart!).",
            "Strategy vs Decorator (Slide 22 Note): Strategy SWAPS one behavior for another (mutually exclusive choices); Decorator STACKS/ADDS layers on top of base behavior.",
        ],
        "blueprint_steps": [
            "1. Create the Strategy Interface declaring the common algorithm method (e.g., interface PaymentStrategy { void pay(int amount); }).",
            "2. Create Concrete Strategy classes implementing the interface — one class per algorithm (e.g., PaypalStrategy, CreditCardStrategy).",
            "3. Create the Context class (e.g., ShoppingCart) that holds a Strategy reference (with setter) OR accepts Strategy in its execution method and delegates to it.",
            "4. Client creates Context and passes/switches Concrete Strategy objects at runtime.",
        ],
        "skeleton_code": """// 1. Strategy Interface
public interface Strategy {
    int execute(int a, int b);
}

// 2. Concrete Strategies
public class AddStrategy implements Strategy {
    public int execute(int a, int b) { return a + b; }
}

public class MultiplyStrategy implements Strategy {
    public int execute(int a, int b) { return a * b; }
}

// 3. Context Class
public class Context {
    private Strategy strategy;

    public void setStrategy(Strategy strategy) {
        this.strategy = strategy;
    }

    public int executeStrategy(int a, int b) {
        return strategy.execute(a, b);
    }
}

// 4. Client chooses strategy at runtime
public class Main {
    public static void main(String[] args) {
        Context ctx = new Context();
        ctx.setStrategy(new AddStrategy());
        System.out.println(ctx.executeStrategy(5, 3)); // 8

        ctx.setStrategy(new MultiplyStrategy());
        System.out.println(ctx.executeStrategy(5, 3)); // 15
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 5 Hands-On: E-Commerce ShoppingCart + PaymentStrategy",
                "problem": "An e-commerce app has a ShoppingCart and two payment methods: PayPal and Credit Card. After adding items, the customer picks which payment method to pay with at runtime.",
                "code": """import java.util.*;

// 1. Strategy Interface
public interface PaymentStrategy {
    void pay(int amount);
}

// 2. Concrete Strategy 1: Credit Card
public class CreditCardStrategy implements PaymentStrategy {
    private String name;
    private String cardNumber;
    private String cvv;
    private String dateOfExpiry;

    public CreditCardStrategy(String nm, String ccNum, String cvv, String expiryDate) {
        this.name = nm;
        this.cardNumber = ccNum;
        this.cvv = cvv;
        this.dateOfExpiry = expiryDate;
    }

    @Override
    public void pay(int amount) {
        System.out.println(amount + " paid with credit/debit card");
    }
}

// 2. Concrete Strategy 2: PayPal
public class PaypalStrategy implements PaymentStrategy {
    private String emailId;
    private String password;

    public PaypalStrategy(String email, String pwd) {
        this.emailId = email;
        this.password = pwd;
    }

    @Override
    public void pay(int amount) {
        System.out.println(amount + " paid using Paypal.");
    }
}

// Helper Item class
public class Item {
    private String upcCode;
    private int price;

    public Item(String upc, int cost) {
        this.upcCode = upc;
        this.price = cost;
    }

    public String getUpcCode() { return upcCode; }
    public int getPrice() { return price; }
}

// 3. Context Class
public class ShoppingCart {
    private List<Item> items = new ArrayList<>();

    public void addItem(Item item) { items.add(item); }
    public void removeItem(Item item) { items.remove(item); }

    public int calculateTotal() {
        int sum = 0;
        for (Item item : items) sum += item.getPrice();
        return sum;
    }

    public void pay(PaymentStrategy paymentMethod) {
        int amount = calculateTotal();
        paymentMethod.pay(amount);
    }
}

// 4. Client Test
public class ShoppingCartTest {
    public static void main(String[] args) {
        ShoppingCart cart = new ShoppingCart();
        cart.addItem(new Item("1234", 10));
        cart.addItem(new Item("5678", 40));

        // Pay by PayPal
        cart.pay(new PaypalStrategy("myemail@example.com", "mypwd"));

        // Pay by Credit Card
        cart.pay(new CreditCardStrategy("Pankaj Kumar", "1234567890123456", "786", "12/15"));
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Strategy = Policy Pattern", "content": "Behavioral pattern! Encapsulates interchangeable algorithms behind one interface so the Context can swap them at runtime (like Collections.sort + Comparator)."},
            {"title": "Strategy vs Decorator", "content": "Strategy = CHOOSE ONE behavior from alternatives (PayPal OR CreditCard). Decorator = ADD/STACK multiple behaviors on top of a base object (Encrypted + Compressed File)."},
            {"title": "Two Context Styles in Strategy", "content": "Either pass Strategy into the method (`cart.pay(new PaypalStrategy(...))`) OR store `private Strategy s;` with `setStrategy(s)`."},
        ],
    },
]
