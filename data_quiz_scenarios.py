# data_quiz_scenarios.py — PURE DATA, ZERO HTML
# Exact Quiz Trainer: Scenario -> Identify Pattern + Write Java Code, Code Blanks, Decision Matrix & Rapid MCQs

QUIZ_SCENARIOS = [
    {
        "id": "SC-01",
        "lab": 4,
        "difficulty": "Core",
        "title": "Coffee Shop Dynamic Add-ons",
        "description": "You are building a coffee ordering system. A basic Coffee has a description and cost ($5). Customers can dynamically add any combination of extras at runtime — Milk (+$2), Sugar (+$1), Caramel (+$3), or even Double Milk — without modifying the basic Coffee class or creating subclasses like MilkSugarCaramelCoffee.",
        "correct_pattern": "decorator",
        "why": "You need to stack arbitrary combinations of optional behaviors/costs onto a base object dynamically at runtime while obeying Open-Closed Principle — classic Decorator!",
        "wrong_reasons": {
            "strategy": "Strategy picks ONE mutually exclusive algorithm, whereas here you STACK multiple toppings (Milk + Caramel + Sugar) on top of Coffee.",
            "bridge": "Bridge separates two fixed orthogonal hierarchies (e.g., Drink × Size), not arbitrary recursive wrapping/stacking.",
            "facade": "Facade hides a complex subsystem behind one simple class; it does not stack dynamic features.",
        },
        "checklist": [
            "Interface `Coffee` with `getDescription()` and `getCost()`",
            "Concrete component `SimpleCoffee implements Coffee`",
            "Abstract `CoffeeDecorator implements Coffee` holding `protected Coffee coffee;`",
            "Concrete decorators (`MilkDecorator`, `SugarDecorator`) calling `coffee.getCost() + ...`",
            "Client stacking wrappers: `new SugarDecorator(new MilkDecorator(new SimpleCoffee()))`",
        ],
        "starter_code": """// Step 1: Write Component Interface (Coffee)
// Step 2: Write Concrete Component (SimpleCoffee)
// Step 3: Write Abstract Decorator (CoffeeDecorator)
// Step 4: Write Concrete Decorators (MilkDecorator, SugarDecorator)
// Step 5: Demonstrate in main()
""",
        "solution_code": """public interface Coffee {
    String getDescription();
    double getCost();
}

public class SimpleCoffee implements Coffee {
    @Override
    public String getDescription() { return "Simple Coffee"; }
    @Override
    public double getCost() { return 5.0; }
}

public abstract class CoffeeDecorator implements Coffee {
    protected Coffee decoratedCoffee;

    public CoffeeDecorator(Coffee coffee) {
        this.decoratedCoffee = coffee;
    }

    @Override
    public String getDescription() { return decoratedCoffee.getDescription(); }
    @Override
    public double getCost() { return decoratedCoffee.getCost(); }
}

public class MilkDecorator extends CoffeeDecorator {
    public MilkDecorator(Coffee coffee) { super(coffee); }
    @Override
    public String getDescription() { return decoratedCoffee.getDescription() + ", Milk"; }
    @Override
    public double getCost() { return decoratedCoffee.getCost() + 2.0; }
}

public class SugarDecorator extends CoffeeDecorator {
    public SugarDecorator(Coffee coffee) { super(coffee); }
    @Override
    public String getDescription() { return decoratedCoffee.getDescription() + ", Sugar"; }
    @Override
    public double getCost() { return decoratedCoffee.getCost() + 1.0; }
}

public class Main {
    public static void main(String[] args) {
        Coffee order = new SugarDecorator(new MilkDecorator(new SimpleCoffee()));
        System.out.println(order.getDescription() + " = $" + order.getCost());
    }
}""",
    },
    {
        "id": "SC-02",
        "lab": 4,
        "difficulty": "Core",
        "title": "Notification Sender Stack (Lab 4 Speaker Note!)",
        "description": "Your app currently has an `SMSNotifier` class that sends SMS alerts. Some VIP customers want the system to send an Email and/or Slack message in addition to SMS whenever a notification is sent. You must extend `SMSNotifier`'s behavior WITHOUT editing the existing `SMSNotifier` class.",
        "correct_pattern": "decorator",
        "why": "This is literally the professor's exact example in Lab 4 Slide 2 speaker notes! Adding Email/Slack notifications on top of SMS without modifying SMSNotifier (Open-Closed Principle) = Decorator Pattern.",
        "wrong_reasons": {
            "strategy": "Strategy replaces SMS with Email; here the user wants SMS PLUS Email PLUS Slack stacked together.",
            "adapter": "No incompatible interface translation is required.",
        },
        "checklist": [
            "Interface `Notifier` with `void send(String msg)`",
            "Concrete `SMSNotifier implements Notifier`",
            "Abstract `NotifierDecorator implements Notifier` holding `protected Notifier wrapped;`",
            "Concrete `EmailDecorator` and `SlackDecorator` calling `super.send(msg)` + own alert",
        ],
        "starter_code": """// Design Notifier + SMSNotifier + NotifierDecorator + EmailDecorator + Main
""",
        "solution_code": """public interface Notifier {
    void send(String message);
}

public class SMSNotifier implements Notifier {
    @Override
    public void send(String message) {
        System.out.println("Sending SMS: " + message);
    }
}

public abstract class NotifierDecorator implements Notifier {
    protected Notifier wrapped;

    public NotifierDecorator(Notifier wrapped) {
        this.wrapped = wrapped;
    }

    @Override
    public void send(String message) {
        wrapped.send(message);
    }
}

public class EmailDecorator extends NotifierDecorator {
    public EmailDecorator(Notifier wrapped) { super(wrapped); }
    @Override
    public void send(String message) {
        super.send(message);
        System.out.println("Sending Email: " + message);
    }
}

public class Main {
    public static void main(String[] args) {
        Notifier notifier = new EmailDecorator(new SMSNotifier());
        notifier.send("Server Alert!");
    }
}""",
    },
    {
        "id": "SC-03",
        "lab": 4,
        "difficulty": "Core",
        "title": "Home Theater One-Button Movie Mode",
        "description": "To watch a movie in a smart home, the user currently has to turn on the `Projector`, set `SoundSystem` volume to 10, dim `Lights` to 20%, and start `StreamingPlayer`. You want to give the client ONE simple method `watchMovie(String title)` and `endMovie()` so the client doesn't interact with all 4 complex subsystem classes directly.",
        "correct_pattern": "facade",
        "why": "Hiding 4 complex subsystem classes & their exact call sequence behind one simple high-level interface (`HomeTheaterFacade.watchMovie()`) is the textbook Facade Pattern.",
        "wrong_reasons": {
            "adapter": "Nothing is incompatible; we are simplifying multiple subsystem calls into one convenient interface.",
            "bridge": "There are no two independent varying hierarchies.",
        },
        "checklist": [
            "Subsystem classes: `Projector`, `SoundSystem`, `Lights`, `StreamingPlayer`",
            "Facade class `HomeTheaterFacade` holding references to all subsystem objects",
            "Simple high-level methods `watchMovie(String movie)` and `endMovie()` coordinating subsystem calls",
            "Client calls ONLY `facade.watchMovie(...)`",
        ],
        "starter_code": """// Write Subsystem classes + HomeTheaterFacade + Client main()
""",
        "solution_code": """class Projector {
    public void on() { System.out.println("Projector ON"); }
    public void off() { System.out.println("Projector OFF"); }
}

class SoundSystem {
    public void setVolume(int level) { System.out.println("Volume set to " + level); }
}

class Lights {
    public void dim(int pct) { System.out.println("Lights dimmed to " + pct + "%"); }
    public void on() { System.out.println("Lights ON"); }
}

class StreamingPlayer {
    public void play(String movie) { System.out.println("Playing: " + movie); }
    public void stop() { System.out.println("Streaming stopped"); }
}

// Facade
public class HomeTheaterFacade {
    private Projector projector = new Projector();
    private SoundSystem sound = new SoundSystem();
    private Lights lights = new Lights();
    private StreamingPlayer player = new StreamingPlayer();

    public void watchMovie(String movie) {
        lights.dim(20);
        projector.on();
        sound.setVolume(10);
        player.play(movie);
    }

    public void endMovie() {
        player.stop();
        projector.off();
        lights.on();
    }
}

public class Main {
    public static void main(String[] args) {
        HomeTheaterFacade theater = new HomeTheaterFacade();
        theater.watchMovie("Inception");
        theater.endMovie();
    }
}""",
    },
    {
        "id": "SC-04",
        "lab": 4,
        "difficulty": "Medium",
        "title": "Online Order Phone Operator (Lab 4 Analogy)",
        "description": "When a customer places an order, the backend must check `InventoryService`, charge `PaymentGateway`, and schedule `ShippingService`. Instead of forcing the client UI to instantiate and call all three departments in order, introduce an `OrderOperator` class exposing a single `placeOrder(String item, double amount)` method.",
        "correct_pattern": "facade",
        "why": "Directly matches Lab 4 Slide 24 (Real-World Analogy): a single operator facade hiding ordering, payment, and delivery subsystems.",
        "wrong_reasons": {
            "decorator": "We are not dynamically wrapping an object with extra features sharing the same interface.",
            "strategy": "All three subsystems work together in sequence; we are not swapping between alternative algorithms.",
        },
        "checklist": [
            "Subsystem classes: `InventoryService`, `PaymentGateway`, `ShippingService`",
            "Facade `OrderOperator` holding all three services",
            "Single method `placeOrder(String item, double amount)` calling them in order",
        ],
        "starter_code": """// Write InventoryService, PaymentGateway, ShippingService, OrderOperator (Facade), and Client
""",
        "solution_code": """class InventoryService {
    public boolean checkStock(String item) {
        System.out.println("Stock verified for: " + item);
        return true;
    }
}

class PaymentGateway {
    public void pay(double amount) {
        System.out.println("Charged $" + amount);
    }
}

class ShippingService {
    public void ship(String item) {
        System.out.println("Shipped: " + item);
    }
}

public class OrderOperator {
    private InventoryService inventory = new InventoryService();
    private PaymentGateway payment = new PaymentGateway();
    private ShippingService shipping = new ShippingService();

    public void placeOrder(String item, double amount) {
        if (inventory.checkStock(item)) {
            payment.pay(amount);
            shipping.ship(item);
        }
    }
}

public class Client {
    public static void main(String[] args) {
        OrderOperator operator = new OrderOperator();
        operator.placeOrder("Laptop", 1200.0);
    }
}""",
    },
    {
        "id": "SC-05",
        "lab": 4,
        "difficulty": "Core",
        "title": "Legacy Payment Gateway Integration",
        "description": "Your new e-commerce checkout expects all gateways to implement `ModernPayment { void payDollars(double amount); }`. However, you must integrate a legacy bank class `OldBankSystem` which only has `makePaymentInCents(int cents)` and cannot be modified. How do you make `OldBankSystem` work with your checkout?",
        "correct_pattern": "adapter",
        "why": "Incompatible interfaces (`payDollars(double)` vs `makePaymentInCents(int)`) + unit conversion (dollars → cents) + cannot modify legacy class = Adapter Pattern!",
        "wrong_reasons": {
            "facade": "Facade simplifies many subsystems; here we are adapting ONE incompatible legacy class to match a required Target interface.",
            "strategy": "Even if you use multiple gateways later, the core problem described here is bridging the incompatible legacy method signature & unit conversion.",
        },
        "checklist": [
            "Target interface `ModernPayment` with `void payDollars(double amount)`",
            "Adaptee class `OldBankSystem` with `void makePaymentInCents(int cents)`",
            "Adapter `BankPaymentAdapter implements ModernPayment` holding `private OldBankSystem oldBank;`",
            "Override `payDollars` to convert `amount * 100` to `int` and delegate to `oldBank.makePaymentInCents(...)`",
        ],
        "starter_code": """// Write ModernPayment (Target), OldBankSystem (Adaptee), BankPaymentAdapter (Adapter), and Main
""",
        "solution_code": """// 1. Target Interface
public interface ModernPayment {
    void payDollars(double amount);
}

// 2. Adaptee (Legacy incompatible class)
public class OldBankSystem {
    public void makePaymentInCents(int cents) {
        System.out.println("Legacy Bank charged: " + cents + " cents");
    }
}

// 3. Adapter
public class BankPaymentAdapter implements ModernPayment {
    private OldBankSystem oldBank;

    public BankPaymentAdapter(OldBankSystem oldBank) {
        this.oldBank = oldBank;
    }

    @Override
    public void payDollars(double amount) {
        int cents = (int) Math.round(amount * 100);
        oldBank.makePaymentInCents(cents);
    }
}

// 4. Client
public class Main {
    public static void main(String[] args) {
        OldBankSystem legacy = new OldBankSystem();
        ModernPayment payment = new BankPaymentAdapter(legacy);
        payment.payDollars(49.99);
    }
}""",
    },
    {
        "id": "SC-06",
        "lab": 4,
        "difficulty": "Core",
        "title": "Media Player Playing Legacy VLC & MP4 Formats",
        "description": "Your `AudioPlayer` expects the `MediaPlayer` interface (`play(String fileName)`), which natively supports MP3 only. You have an existing `VlcPlayer` class with an incompatible method `playVlc(String fileName)`. Make `AudioPlayer` able to play VLC files through the `MediaPlayer` interface.",
        "correct_pattern": "adapter",
        "why": "Translating `MediaPlayer.play()` into `VlcPlayer.playVlc()` so two incompatible interfaces collaborate is the classic Adapter Pattern (even hinted in Lab 4 Slide 25 notes!).",
        "wrong_reasons": {
            "decorator": "VlcPlayer does not implement MediaPlayer, so you cannot decorate it — you must adapt it.",
            "flyweight": "Not a RAM/object-sharing problem.",
        },
        "checklist": [
            "Target interface `MediaPlayer { void play(String fileName); }`",
            "Adaptee `VlcPlayer { void playVlc(String fileName); }`",
            "Adapter `MediaAdapter implements MediaPlayer` wrapping `VlcPlayer`",
            "Client calling `adapter.play(\"movie.vlc\")`",
        ],
        "starter_code": """// Write MediaPlayer, VlcPlayer, MediaAdapter, and Main
""",
        "solution_code": """public interface MediaPlayer {
    void play(String fileName);
}

public class VlcPlayer {
    public void playVlc(String fileName) {
        System.out.println("Playing VLC file: " + fileName);
    }
}

public class MediaAdapter implements MediaPlayer {
    private VlcPlayer vlcPlayer;

    public MediaAdapter(VlcPlayer vlcPlayer) {
        this.vlcPlayer = vlcPlayer;
    }

    @Override
    public void play(String fileName) {
        vlcPlayer.playVlc(fileName);
    }
}

public class Main {
    public static void main(String[] args) {
        MediaPlayer player = new MediaAdapter(new VlcPlayer());
        player.play("lecture.vlc");
    }
}""",
    },
    {
        "id": "SC-07",
        "lab": 5,
        "difficulty": "Core",
        "title": "Remote Controls × Electronic Devices",
        "description": "You are designing software for universal remotes (`BasicRemote`, `AdvancedRemote` with mute) that control different devices (`TV`, `Radio`). Both the Remote types and the Device types will grow independently in the future. Avoid creating `BasicTVRemote`, `AdvancedTVRemote`, `BasicRadioRemote`, `AdvancedRadioRemote`.",
        "correct_pattern": "bridge",
        "why": "Two independent hierarchies — Abstraction (`Remote`: Basic/Advanced) and Implementation (`Device`: TV/Radio) — that must vary independently without M×N subclass explosion = Bridge Pattern!",
        "wrong_reasons": {
            "adapter": "We are designing both hierarchies cleanly upfront to vary independently, not patching an existing incompatible legacy API.",
            "decorator": "We are not stacking recursive layers of the same interface; Remote and Device are two distinct hierarchies.",
        },
        "checklist": [
            "Implementor interface `Device` (`turnOn()`, `turnOff()`, `setVolume(int)`)",
            "Concrete Implementors: `TV implements Device`, `Radio implements Device`",
            "Abstraction `abstract class Remote` holding `protected Device device;`",
            "Refined Abstractions: `BasicRemote`, `AdvancedRemote` (with `mute()`)",
            "Client pairing `new AdvancedRemote(new TV())` and `new BasicRemote(new Radio())`",
        ],
        "starter_code": """// Write Device (Implementor), TV & Radio, Remote (Abstraction), BasicRemote & AdvancedRemote, Main
""",
        "solution_code": """// 1. Implementor
public interface Device {
    void turnOn();
    void setVolume(int vol);
}

// 2. Concrete Implementors
public class TV implements Device {
    public void turnOn() { System.out.println("TV ON"); }
    public void setVolume(int vol) { System.out.println("TV volume: " + vol); }
}

public class Radio implements Device {
    public void turnOn() { System.out.println("Radio ON"); }
    public void setVolume(int vol) { System.out.println("Radio volume: " + vol); }
}

// 3. Abstraction (holds Bridge reference)
public abstract class Remote {
    protected Device device;

    public Remote(Device device) {
        this.device = device;
    }

    public abstract void powerOn();
}

// 4. Refined Abstractions
public class BasicRemote extends Remote {
    public BasicRemote(Device device) { super(device); }
    public void powerOn() {
        System.out.print("BasicRemote -> ");
        device.turnOn();
    }
}

public class AdvancedRemote extends Remote {
    public AdvancedRemote(Device device) { super(device); }
    public void powerOn() {
        System.out.print("AdvancedRemote -> ");
        device.turnOn();
    }
    public void mute() {
        System.out.print("AdvancedRemote Mute -> ");
        device.setVolume(0);
    }
}

// 5. Client
public class Main {
    public static void main(String[] args) {
        Remote tvRemote = new BasicRemote(new TV());
        tvRemote.powerOn();

        AdvancedRemote radioRemote = new AdvancedRemote(new Radio());
        radioRemote.powerOn();
        radioRemote.mute();
    }
}""",
    },
    {
        "id": "SC-08",
        "lab": 5,
        "difficulty": "Medium",
        "title": "Cross-Platform Shapes & Rendering Engines",
        "description": "A graphics app draws `Circle` and `Square` shapes, and must support multiple rendering APIs (`VectorRenderer` and `RasterRenderer`). Adding a new shape (`Triangle`) or a new renderer (`OpenGLRenderer`) must NOT force you to modify existing classes or create `VectorCircle`, `RasterCircle`, etc.",
        "correct_pattern": "bridge",
        "why": "Shape (Abstraction: Circle, Square) and Renderer (Implementation: Vector, Raster) are two independent hierarchies connected by composition (`protected Renderer renderer;`) = Bridge Pattern!",
        "wrong_reasons": {
            "decorator": "Renderer is a separate hierarchy ('how it renders'), not a wrapper implementing Shape.",
            "strategy": "Both Shape and Renderer have full independent hierarchies (Refined Abstractions × Concrete Implementors), which is the hallmark of Bridge.",
        },
        "checklist": [
            "Implementor `Renderer { void renderShape(String name); }`",
            "Concrete Implementors: `VectorRenderer`, `RasterRenderer`",
            "Abstraction `abstract class Shape` with `protected Renderer renderer;`",
            "Refined Abstractions: `Circle`, `Square` calling `renderer.renderShape(...)`",
        ],
        "starter_code": """// Write Renderer, VectorRenderer, RasterRenderer, Shape, Circle, Square, Main
""",
        "solution_code": """public interface Renderer {
    void renderShape(String shapeName);
}

public class VectorRenderer implements Renderer {
    public void renderShape(String shapeName) {
        System.out.println("Drawing " + shapeName + " as VECTORS");
    }
}

public class RasterRenderer implements Renderer {
    public void renderShape(String shapeName) {
        System.out.println("Drawing " + shapeName + " as PIXELS");
    }
}

public abstract class Shape {
    protected Renderer renderer;
    public Shape(Renderer renderer) { this.renderer = renderer; }
    public abstract void draw();
}

public class Circle extends Shape {
    public Circle(Renderer renderer) { super(renderer); }
    public void draw() { renderer.renderShape("Circle"); }
}

public class Square extends Shape {
    public Square(Renderer renderer) { super(renderer); }
    public void draw() { renderer.renderShape("Square"); }
}

public class Main {
    public static void main(String[] args) {
        Shape c = new Circle(new VectorRenderer());
        Shape s = new Square(new RasterRenderer());
        c.draw();
        s.draw();
    }
}""",
    },
    {
        "id": "SC-09",
        "lab": 5,
        "difficulty": "Core",
        "title": "Text Editor with 1,000,000 Characters (Lab 5 Example)",
        "description": "You are building a text editor that holds a million characters in a document. Each character has `{symbol, font, size}` (which repeat heavily across the document) and `{row, col}` (which is unique for every single character). Storing all 5 fields in every object crashes RAM. Redesign it to drastically cut memory.",
        "correct_pattern": "flyweight",
        "why": "Huge number of objects + RAM exhaustion + clear split between shared Intrinsic State (`symbol, font, size`) and unique Extrinsic State (`row, col`) = Flyweight Pattern! (Lab 5 Slide 14).",
        "wrong_reasons": {
            "facade": "Facade does not reduce RAM or cache shared object state.",
            "decorator": "Decorator wraps objects; it does not pool/share intrinsic state via a HashMap factory.",
        },
        "checklist": [
            "Flyweight `CharacterStyle` (or `Glyph`) holding Intrinsic fields: `symbol, font, size` + `draw(int row, int col)`",
            "Factory `CharacterFactory` with `static Map<String, CharacterStyle> cache = new HashMap<>()`",
            "Context `DocCharacter` holding Extrinsic fields (`row, col`) + reference to shared `CharacterStyle`",
            "Demo showing repeated `'B'` reuses the exact same Flyweight reference",
        ],
        "starter_code": """// Write CharacterStyle (Flyweight), CharacterFactory (HashMap cache), DocCharacter (Context), Main
""",
        "solution_code": """import java.util.*;

// 1. Flyweight (Intrinsic shared state)
class CharacterStyle {
    private char symbol;
    private String font;
    private int size;

    public CharacterStyle(char symbol, String font, int size) {
        this.symbol = symbol;
        this.font = font;
        this.size = size;
    }

    public void display(int row, int col) {
        System.out.println("'" + symbol + "' [" + font + "," + size + "] at (" + row + "," + col + ")");
    }
}

// 2. Flyweight Factory
class CharacterFactory {
    private static Map<String, CharacterStyle> cache = new HashMap<>();

    public static CharacterStyle getCharacter(char symbol, String font, int size) {
        String key = symbol + "_" + font + "_" + size;
        CharacterStyle style = cache.get(key);
        if (style == null) {
            style = new CharacterStyle(symbol, font, size);
            cache.put(key, style);
        }
        return style;
    }
}

// 3. Context (Extrinsic unique state)
class DocCharacter {
    private int row, col;
    private CharacterStyle style;

    public DocCharacter(int row, int col, CharacterStyle style) {
        this.row = row;
        this.col = col;
        this.style = style;
    }

    public void display() {
        style.display(row, col);
    }
}

public class Main {
    public static void main(String[] args) {
        CharacterStyle b1 = CharacterFactory.getCharacter('B', "Arial", 12);
        CharacterStyle b2 = CharacterFactory.getCharacter('B', "Arial", 12);
        System.out.println("Same object shared? " + (b1 == b2)); // true!

        new DocCharacter(1, 1, b1).display();
        new DocCharacter(1, 5, b2).display();
    }
}""",
    },
    {
        "id": "SC-10",
        "lab": 5,
        "difficulty": "Medium",
        "title": "Multiplayer Game Particles / Bullets RAM Optimization",
        "description": "A battle-royale shooter spawns 500,000 bullets and explosion particles on screen. Every bullet shares heavy `color` and `spriteImage` data by weapon type (`Laser`, `Rocket`), while each active bullet only differs in its current `(x, y)` position and `speed`. Optimize memory usage.",
        "correct_pattern": "flyweight",
        "why": "500,000 objects exhausting memory where heavy visual assets (`color, spriteImage`) are shared Intrinsic State and `(x, y, speed)` are Extrinsic State = Flyweight Pattern!",
        "wrong_reasons": {
            "bridge": "Bridge does not cache/share instances to save RAM.",
            "adapter": "No interface incompatibility exists.",
        },
        "checklist": [
            "Flyweight `BulletType` storing `name, color, sprite` + `render(int x, int y, int speed)`",
            "Factory `BulletFactory` caching `BulletType` in a `HashMap`",
            "Context `Bullet` storing `x, y, speed` + `BulletType` reference",
        ],
        "starter_code": """// Write BulletType, BulletFactory, Bullet, and Main
""",
        "solution_code": """import java.util.*;

class BulletType {
    private String name;
    private String color;
    private String sprite;

    public BulletType(String name, String color, String sprite) {
        this.name = name;
        this.color = color;
        this.sprite = sprite;
    }

    public void render(int x, int y, int speed) {
        System.out.println(name + " [" + color + "," + sprite + "] at (" + x + "," + y + ") speed=" + speed);
    }
}

class BulletFactory {
    private static Map<String, BulletType> cache = new HashMap<>();

    public static BulletType getBulletType(String name, String color, String sprite) {
        String key = name + "_" + color + "_" + sprite;
        BulletType type = cache.get(key);
        if (type == null) {
            type = new BulletType(name, color, sprite);
            cache.put(key, type);
        }
        return type;
    }
}

class Bullet {
    private int x, y, speed;
    private BulletType type;

    public Bullet(int x, int y, int speed, BulletType type) {
        this.x = x;
        this.y = y;
        this.speed = speed;
        this.type = type;
    }

    public void render() {
        type.render(x, y, speed);
    }
}

public class Main {
    public static void main(String[] args) {
        BulletType laser = BulletFactory.getBulletType("Laser", "Red", "laser.png");
        Bullet b1 = new Bullet(10, 20, 100, laser);
        Bullet b2 = new Bullet(30, 40, 120, BulletFactory.getBulletType("Laser", "Red", "laser.png"));
        b1.render();
        b2.render();
    }
}""",
    },
    {
        "id": "SC-11",
        "lab": 5,
        "difficulty": "Core",
        "title": "GPS Navigation Route Algorithms",
        "description": "A Maps app calculates routes between two cities. Depending on what the user chooses at runtime, it must calculate the route using `CarRoute`, `WalkingRoute`, or `PublicTransitRoute` algorithms. You want to easily add `BikeRoute` later without adding giant `if-else` blocks inside the `Navigator` class.",
        "correct_pattern": "strategy",
        "why": "Multiple interchangeable algorithms (`Car`, `Walking`, `Transit`) for the same task (`buildRoute`) swapped dynamically at runtime inside a `Navigator` context = Strategy Pattern!",
        "wrong_reasons": {
            "decorator": "You don't stack Driving + Walking simultaneously; you pick ONE route algorithm at a time.",
            "facade": "Navigator is swapping interchangeable algorithms, not hiding a multi-step subsystem.",
        },
        "checklist": [
            "Strategy interface `RouteStrategy { void buildRoute(String a, String b); }`",
            "Concrete strategies: `CarRoute`, `WalkingRoute`, `TransitRoute`",
            "Context `Navigator` holding `private RouteStrategy strategy;` + `setStrategy(...)` + `navigate(a, b)`",
            "Client switching strategies at runtime",
        ],
        "starter_code": """// Write RouteStrategy, CarRoute, WalkingRoute, Navigator (Context), Main
""",
        "solution_code": """// 1. Strategy Interface
public interface RouteStrategy {
    void buildRoute(String origin, String destination);
}

// 2. Concrete Strategies
public class CarRoute implements RouteStrategy {
    @Override
    public void buildRoute(String origin, String destination) {
        System.out.println("Driving route from " + origin + " to " + destination);
    }
}

public class WalkingRoute implements RouteStrategy {
    @Override
    public void buildRoute(String origin, String destination) {
        System.out.println("Walking route from " + origin + " to " + destination);
    }
}

// 3. Context
public class Navigator {
    private RouteStrategy strategy;

    public void setStrategy(RouteStrategy strategy) {
        this.strategy = strategy;
    }

    public void navigate(String origin, String destination) {
        strategy.buildRoute(origin, destination);
    }
}

// 4. Client
public class Main {
    public static void main(String[] args) {
        Navigator nav = new Navigator();
        nav.setStrategy(new CarRoute());
        nav.navigate("Cairo", "Alexandria");

        nav.setStrategy(new WalkingRoute());
        nav.navigate("Home", "University");
    }
}""",
    },
    {
        "id": "SC-12",
        "lab": 5,
        "difficulty": "Medium",
        "title": "Store Discount Policy Engine",
        "description": "An online store applies different discount policies at checkout depending on the active promotion: `NoDiscount` (0%), `SeasonalDiscount` (15% off), or `VIPDiscount` (30% off). The checkout `PriceCalculator` must let the cashier switch the discount policy dynamically at runtime.",
        "correct_pattern": "strategy",
        "why": "Interchangeable pricing/discount policies chosen at runtime (remember Strategy is literally also called the Policy Pattern!) = Strategy Pattern!",
        "wrong_reasons": {
            "adapter": "All policies share the same expected interface; nothing is incompatible.",
            "flyweight": "No memory/object pooling problem.",
        },
        "checklist": [
            "Strategy interface `DiscountStrategy { double applyDiscount(double price); }`",
            "Concrete strategies: `SeasonalDiscount`, `VIPDiscount`",
            "Context `PriceCalculator` holding/receiving `DiscountStrategy`",
            "Client switching discount policies at runtime",
        ],
        "starter_code": """// Write DiscountStrategy, SeasonalDiscount, VIPDiscount, PriceCalculator, Main
""",
        "solution_code": """public interface DiscountStrategy {
    double applyDiscount(double price);
}

public class SeasonalDiscount implements DiscountStrategy {
    @Override
    public double applyDiscount(double price) {
        return price * 0.85; // 15% off
    }
}

public class VIPDiscount implements DiscountStrategy {
    @Override
    public double applyDiscount(double price) {
        return price * 0.70; // 30% off
    }
}

public class PriceCalculator {
    private DiscountStrategy strategy;

    public void setStrategy(DiscountStrategy strategy) {
        this.strategy = strategy;
    }

    public double checkout(double price) {
        return strategy.applyDiscount(price);
    }
}

public class Main {
    public static void main(String[] args) {
        PriceCalculator calc = new PriceCalculator();
        calc.setStrategy(new SeasonalDiscount());
        System.out.println("Seasonal: $" + calc.checkout(200));

        calc.setStrategy(new VIPDiscount());
        System.out.println("VIP: $" + calc.checkout(200));
    }
}""",
    },
]

CODE_BLANKS = [
    {
        "id": "CB-1",
        "pattern": "Decorator",
        "lab": 4,
        "title": "Abstract Decorator Header (IS-A + HAS-A)",
        "snippet": "public abstract class ShapeDecorator ________ Shape {\n    protected Shape decoratedShape;\n    public ShapeDecorator(Shape s) { this.decoratedShape = s; }\n}",
        "prompt": "Fill the Java keyword so ShapeDecorator adheres to the same interface as Circle & Rectangle:",
        "answers": ["implements"],
        "hint": "Shape is an interface.",
        "explanation": "In Decorator, the abstract decorator MUST `implements` the component interface AND hold a reference to it.",
    },
    {
        "id": "CB-2",
        "pattern": "Decorator",
        "lab": 4,
        "title": "Concrete Decorator Constructor Delegation",
        "snippet": "public class RedShapeDecorator extends ShapeDecorator {\n    public RedShapeDecorator(Shape decoratedShape) {\n        ________(decoratedShape);\n    }\n}",
        "prompt": "Fill the keyword that passes decoratedShape up to ShapeDecorator's constructor:",
        "answers": ["super"],
        "hint": "Calls the parent class constructor.",
        "explanation": "`super(decoratedShape);` initializes the wrapped reference stored in `ShapeDecorator`.",
    },
    {
        "id": "CB-3",
        "pattern": "Facade",
        "lab": 4,
        "title": "Facade Hiding Subsystem Initialization",
        "snippet": "public class ShopKeeper {\n    private MobileShop iphone;\n    public ShopKeeper() {\n        iphone = new ________();\n    }\n    public void iphoneSale() { iphone.modelNo(); iphone.price(); }\n}",
        "prompt": "Which concrete subsystem class is instantiated inside ShopKeeper's constructor?",
        "answers": ["Iphone"],
        "hint": "Matches the Iphone class in Lab 4 Slide 36.",
        "explanation": "The Facade (`ShopKeeper`) instantiates subsystem objects (`new Iphone()`) so the client never has to.",
    },
    {
        "id": "CB-4",
        "pattern": "Facade",
        "lab": 4,
        "title": "Client Calling Only the Facade",
        "snippet": "ShopKeeper sk = new ShopKeeper();\nsk.________(); // shows Samsung modelNo & price",
        "prompt": "What simplified method name on ShopKeeper handles Samsung info (Lab 4 Slide 36)?",
        "answers": ["samsungSale"],
        "hint": "Follows the same naming as iphoneSale().",
        "explanation": "The client calls `sk.samsungSale()` instead of instantiating `Samsung` and calling `modelNo()` + `price()` manually.",
    },
    {
        "id": "CB-5",
        "pattern": "Adapter",
        "lab": 4,
        "title": "Adapter Class Declaration",
        "snippet": "public class ChargerAdapter implements ________ {\n    private ChargerMicroUSB chargerMicroUSB;\n    public ChargerAdapter(ChargerMicroUSB m) { this.chargerMicroUSB = m; }\n}",
        "prompt": "Which Target interface must ChargerAdapter implement so the Type-C phone accepts it?",
        "answers": ["IChargerTypeC"],
        "hint": "Target interface from Lab 4 Slide 53.",
        "explanation": "Adapter ALWAYS implements the Target interface (`IChargerTypeC`) while holding the Adaptee (`ChargerMicroUSB`).",
    },
    {
        "id": "CB-6",
        "pattern": "Adapter",
        "lab": 4,
        "title": "Adapter Translation Delegation",
        "snippet": "@Override\npublic void chargeTypeC() {\n    System.out.println(\"Converting Type C to Micro USB\");\n    chargerMicroUSB.________();\n}",
        "prompt": "Which Adaptee method does ChargerAdapter delegate to inside chargeTypeC()?",
        "answers": ["chargeMicroUSB"],
        "hint": "The incompatible method on ChargerMicroUSB.",
        "explanation": "Inside the Target method `chargeTypeC()`, the Adapter delegates to `chargerMicroUSB.chargeMicroUSB()`.",
    },
    {
        "id": "CB-7",
        "pattern": "Bridge",
        "lab": 5,
        "title": "Bridge Link Inside Abstraction",
        "snippet": "abstract class Transport {\n    protected ________ engine;\n    public Transport(Engine engine) {\n        this.engine = engine;\n        this.engine.start();\n    }\n    abstract void drive();\n}",
        "prompt": "What is the type of the bridge attribute linking Transport to the implementation hierarchy?",
        "answers": ["Engine"],
        "hint": "The Implementor interface in Lab 5 Slides 9–10.",
        "explanation": "The Abstraction (`Transport`) holds a reference to the Implementor interface (`protected Engine engine;`) — NOT a concrete class!",
    },
    {
        "id": "CB-8",
        "pattern": "Bridge",
        "lab": 5,
        "title": "Refined Abstraction Inheritance",
        "snippet": "class Plane ________ Transport {\n    public Plane(Engine engine) { super(engine); }\n    public void drive() { engine.move(); System.out.println(\"Plane is flying.\"); }\n}",
        "prompt": "Fill the keyword connecting Refined Abstraction `Plane` to abstract class `Transport`:",
        "answers": ["extends"],
        "hint": "Transport is an abstract class.",
        "explanation": "Refined Abstractions (`Car`, `Plane`) `extends` the abstract `Transport` class and reuse `protected Engine engine`.",
    },
    {
        "id": "CB-9",
        "pattern": "Flyweight",
        "lab": 5,
        "title": "Flyweight Factory Cache Check",
        "snippet": "TreeType result = treeTypes.get(key);\nif (result == ________) {\n    result = new TreeType(name, color);\n    treeTypes.put(key, result);\n}\nreturn result;",
        "prompt": "Fill the condition that checks if the Flyweight is NOT yet in the cache:",
        "answers": ["null"],
        "hint": "What does Map.get(key) return when the key is absent?",
        "explanation": "Only create a new `TreeType` when `treeTypes.get(key)` returns `null`; otherwise reuse the cached instance!",
    },
    {
        "id": "CB-10",
        "pattern": "Flyweight",
        "lab": 5,
        "title": "Passing Extrinsic State to Flyweight",
        "snippet": "class Tree {\n    private int x, y;\n    private TreeType type;\n    public void draw() {\n        type.draw(________);\n    }\n}",
        "prompt": "What arguments (extrinsic state) does Tree pass to `type.draw(...)`?",
        "answers": ["x, y", "x,y"],
        "hint": "The unique coordinates stored in Tree.",
        "explanation": "Extrinsic state (`x, y`) lives in `Tree` and is passed into the shared Flyweight's `type.draw(x, y)` method.",
    },
    {
        "id": "CB-11",
        "pattern": "Strategy",
        "lab": 5,
        "title": "Context Delegating to Strategy",
        "snippet": "public void pay(________ paymentMethod) {\n    int amount = calculateTotal();\n    paymentMethod.pay(amount);\n}",
        "prompt": "What interface type should ShoppingCart.pay() accept so ANY payment method works?",
        "answers": ["PaymentStrategy"],
        "hint": "Strategy interface from Lab 5 Slide 33.",
        "explanation": "Context always depends on the Strategy interface (`PaymentStrategy`), never on concrete classes like `PaypalStrategy`.",
    },
    {
        "id": "CB-12",
        "pattern": "Strategy",
        "lab": 5,
        "title": "Concrete Strategy Implementation",
        "snippet": "public class PaypalStrategy ________ PaymentStrategy {\n    public void pay(int amount) {\n        System.out.println(amount + \" paid using Paypal.\");\n    }\n}",
        "prompt": "Fill the Java keyword making PaypalStrategy a concrete PaymentStrategy:",
        "answers": ["implements"],
        "hint": "PaymentStrategy is an interface.",
        "explanation": "Every Concrete Strategy `implements` the Strategy interface so they are interchangeable inside the Context.",
    },
]

RAPID_MCQS = [
    {
        "id": "Q1",
        "lab": 4,
        "pattern": "Decorator",
        "q": "You have a `File` class and want to dynamically combine Encryption, Compression, and Lowercase formatting at runtime without creating a subclass for every combination. Which pattern?",
        "options": ["Facade", "Decorator", "Adapter", "Flyweight"],
        "ans": 1,
        "explanation": "Decorator wraps objects dynamically to stack arbitrary combinations of behaviors while avoiding subclass explosion (Lab 4 Slides 3–8).",
    },
    {
        "id": "Q2",
        "lab": 4,
        "pattern": "Facade",
        "q": "A client only wants to ask a `HotelKeeper` for a Veg or Non-Veg menu without knowing about the internal restaurant classes inside the hotel. Which pattern?",
        "options": ["Adapter", "Bridge", "Facade", "Strategy"],
        "ans": 2,
        "explanation": "Facade provides a single simple entry point (`HotelKeeper`) hiding complex internal subsystem classes (Lab 4 Slides 26–31).",
    },
    {
        "id": "Q3",
        "lab": 4,
        "pattern": "Adapter",
        "q": "A US library returns car speed in MPH (`Movable`), and your UK client needs km/h (`MovableAdapter`) without editing the US class. Which pattern?",
        "options": ["Adapter", "Decorator", "Bridge", "Flyweight"],
        "ans": 0,
        "explanation": "Adapter translates one incompatible interface/format into another expected by the client (Lab 4 Slide 44).",
    },
    {
        "id": "Q4",
        "lab": 5,
        "pattern": "Bridge",
        "q": "You have `Transport` (`Car`, `Plane`) and `Engine` (`GasEngine`, `ElectricEngine`) and want both hierarchies to evolve independently without creating `GasCar`, `ElectricPlane`, etc. Which pattern?",
        "options": ["Adapter", "Decorator", "Bridge", "Flyweight"],
        "ans": 2,
        "explanation": "Bridge decouples Abstraction (`Transport`) from Implementation (`Engine`) so both vary independently (Lab 5 Slides 8–11).",
    },
    {
        "id": "Q5",
        "lab": 5,
        "pattern": "Flyweight",
        "q": "A 3D game renders 2 million trees in a forest, and RAM overflows because every tree duplicates `name`, `color`, and `texture`. Which pattern?",
        "options": ["Facade", "Flyweight", "Strategy", "Decorator"],
        "ans": 1,
        "explanation": "Flyweight shares common Intrinsic State (`TreeType`) via a Factory cache so millions of objects fit in RAM (Lab 5 Slides 13–20).",
    },
    {
        "id": "Q6",
        "lab": 5,
        "pattern": "Strategy",
        "q": "In an e-commerce app, a `ShoppingCart` lets the user choose between `PaypalStrategy` and `CreditCardStrategy` at runtime during checkout. Which pattern?",
        "options": ["Decorator", "Facade", "Adapter", "Strategy"],
        "ans": 3,
        "explanation": "Strategy encapsulates interchangeable algorithms/policies and lets the client pick one at runtime (Lab 5 Slides 22–38).",
    },
    {
        "id": "Q7",
        "lab": 4,
        "pattern": "Decorator",
        "q": "What is the key structural difference between Decorator and Proxy (Lab 4 Slide 15)?",
        "options": [
            "Decorator uses inheritance; Proxy uses composition",
            "Proxy manages its service lifecycle itself (same interface); Decorator composition is controlled by the client to enhance behavior",
            "Proxy is behavioral; Decorator is creational",
            "Decorator cannot delegate work to another object",
        ],
        "ans": 1,
        "explanation": "Lab 4 Slide 15: Both use composition & delegation, but Proxy manages service lifecycle on its own while client controls Decorator wrapping.",
    },
    {
        "id": "Q8",
        "lab": 5,
        "pattern": "Strategy",
        "q": "Which of the 6 patterns in Labs 4 & 5 is a BEHAVIORAL design pattern (all other 5 are Structural)?",
        "options": ["Bridge", "Flyweight", "Strategy", "Decorator"],
        "ans": 2,
        "explanation": "Decorator, Facade, Adapter, Bridge, and Flyweight are Structural patterns. Strategy is the ONLY Behavioral pattern in Labs 4–5!",
    },
    {
        "id": "Q9",
        "lab": 5,
        "pattern": "Flyweight",
        "q": "In a Text Editor using Flyweight, which attributes of a Character are INTRINSIC (shared) vs EXTRINSIC (unique)?",
        "options": [
            "Intrinsic: (row, col) | Extrinsic: (name, font, size)",
            "Intrinsic: (name, font, size) | Extrinsic: (row, col)",
            "All 5 attributes are Intrinsic",
            "All 5 attributes are Extrinsic",
        ],
        "ans": 1,
        "explanation": "Lab 5 Slide 14: `{name, font, size}` are identical across repeated letters (Intrinsic/shared); `{row, col}` differ for every character position (Extrinsic/unique).",
    },
    {
        "id": "Q10",
        "lab": 5,
        "pattern": "Strategy",
        "q": "What is another common name for the Strategy Pattern, and what classic Java API uses it (Lab 5 Slide 23)?",
        "options": [
            "Wrapper Pattern — BufferedInputStream",
            "Policy Pattern — Collections.sort() with Comparator",
            "Handle Pattern — HashMap.get()",
            "Gate Pattern — System.out.println()",
        ],
        "ans": 1,
        "explanation": "Lab 5 Slide 23: Strategy is also known as the Policy Pattern, famously exemplified by `Collections.sort()` accepting a `Comparator`.",
    },
    {
        "id": "Q11",
        "lab": 4,
        "pattern": "Adapter",
        "q": "In the Type-C / Micro-USB Hands-on (Lab 4 Slide 53), what is the relationship of `ChargerAdapter` to `IChargerTypeC` and `ChargerMicroUSB`?",
        "options": [
            "Extends ChargerMicroUSB and ignores IChargerTypeC",
            "Implements IChargerTypeC (Target) and holds a private ChargerMicroUSB (Adaptee) reference",
            "Implements both interfaces without holding any field",
            "Instantiates both inside a static HashMap",
        ],
        "ans": 1,
        "explanation": "Object Adapter implements the Target interface (`IChargerTypeC`) and wraps the Adaptee (`private ChargerMicroUSB chargerMicroUSB;`).",
    },
    {
        "id": "Q12",
        "lab": 5,
        "pattern": "Strategy",
        "q": "According to Lab 5 Slide 22 notes, how do you distinguish Decorator from Strategy when both use composition?",
        "options": [
            "Decorator adds/stacks extra behaviors around an object; Strategy selects/replaces ONE algorithm among choices",
            "Strategy uses inheritance while Decorator uses composition",
            "Decorator is only for databases; Strategy is only for UI",
            "There is no difference",
        ],
        "ans": 0,
        "explanation": "Lab 5 Slide 22 speaker notes: Decorator repeatedly adds/removes wrapped features; Strategy chooses/swaps one behavior among multiple options.",
    },
    {
        "id": "Q13",
        "lab": 5,
        "pattern": "Bridge",
        "q": "In the Bridge Pattern, what do 'Abstraction' and 'Implementation' represent (Lab 5 Slide 3)?",
        "options": [
            "Abstraction = database; Implementation = HTML",
            "Abstraction = what something IS (entity, e.g., GUI / Transport); Implementation = what something DOES (behavior, e.g., OS API / Engine)",
            "Abstraction = HashMap cache; Implementation = coordinates",
            "Abstraction = old legacy class; Implementation = new interface",
        ],
        "ans": 1,
        "explanation": "Lab 5 Slide 3: Abstraction is what something 'is' (entity like GUI or Transport); Implementation is what something 'does' (behavior like OS APIs or Engine).",
    },
    {
        "id": "Q14",
        "lab": 4,
        "pattern": "Facade",
        "q": "You want to integrate a massive 3rd-party video conversion library that has 40 classes, but your app only needs one method `convertVideo(file, format)`. Which pattern fits best?",
        "options": ["Flyweight", "Facade", "Decorator", "Bridge"],
        "ans": 1,
        "explanation": "Lab 4 Slide 23: Facade is handy when integrating a sophisticated library with dozens of features when your app only needs a simple subset.",
    },
    {
        "id": "Q15",
        "lab": 4,
        "pattern": "Decorator",
        "q": "Why must `ShapeDecorator` BOTH implement `Shape` AND hold a `Shape` reference?",
        "options": [
            "So a decorated shape can be treated as a `Shape` AND wrapped again by another decorator",
            "Because Java forbids interfaces from having methods",
            "To cache shapes inside a HashMap",
            "To convert Circle into Rectangle",
        ],
        "ans": 0,
        "explanation": "Implementing the same interface lets clients treat plain and wrapped objects identically — and allows infinite recursive stacking!",
    },
    {
        "id": "Q16",
        "lab": 5,
        "pattern": "Flyweight",
        "q": "Which Java data structure is the core of `TreeFactory` in the Flyweight Pattern to prevent duplicate object creation?",
        "options": ["LinkedList", "HashMap (Map<String, TreeType>)", "Stack", "PriorityQueue"],
        "ans": 1,
        "explanation": "`static Map<String, TreeType> treeTypes = new HashMap<>();` caches each unique intrinsic combination by key.",
    },
    {
        "id": "Q17",
        "lab": 5,
        "pattern": "Bridge",
        "q": "A company builds a reporting system with 3 report types (`SalesReport`, `AuditReport`, `TaxReport`) that can each export to 4 formats (`PDF`, `CSV`, `HTML`, `JSON`). You want both sides to grow cleanly without 12 subclasses. Which pattern?",
        "options": ["Adapter", "Facade", "Bridge", "Flyweight"],
        "ans": 2,
        "explanation": "Two independent orthogonal dimensions (Report Type × Export Format) growing separately = Bridge Pattern (3 + 4 = 7 classes instead of 3 × 4 = 12).",
    },
    {
        "id": "Q18",
        "lab": 4,
        "pattern": "Adapter",
        "q": "Your system uses `JSONAnalytics` (`processJSON(String)`), but a stock-market provider only returns XML via `XmlStockFeed.getXmlData()`. You cannot change the stock provider. Which pattern?",
        "options": ["Adapter", "Flyweight", "Bridge", "Facade"],
        "ans": 0,
        "explanation": "Converting an incompatible XML provider interface into the expected JSON interface without modifying the provider = Adapter Pattern.",
    },
]

DECISION_GUIDE = {
    "quick_matrix": [
        {"pattern": "Decorator", "lab": "Lab 4", "cat": "Structural", "trigger": "Add/stack optional features dynamically at runtime; avoid subclass combinations; Open-Closed Principle", "java_signature": "abstract class XDecorator implements X { protected X wrapped; }"},
        {"pattern": "Facade", "lab": "Lab 4", "cat": "Structural", "trigger": "Hide complex multi-class subsystem behind ONE simple entry-point class (Keeper / Operator)", "java_signature": "class Facade { private SubA a; private SubB b; public void simpleAction() {...} }"},
        {"pattern": "Adapter", "lab": "Lab 4", "cat": "Structural", "trigger": "Two INCOMPATIBLE interfaces (legacy / 3rd-party / unit conversion) must work together", "java_signature": "class MyAdapter implements Target { private Adaptee old; }"},
        {"pattern": "Bridge", "lab": "Lab 5", "cat": "Structural", "trigger": "TWO independent hierarchies (Entity × Behavior) varying separately; avoid M × N classes", "java_signature": "abstract class Abstraction { protected Implementor impl; }"},
        {"pattern": "Flyweight", "lab": "Lab 5", "cat": "Structural", "trigger": "Millions of objects hurting RAM; split shared Intrinsic state (HashMap cache) vs unique Extrinsic state", "java_signature": "static Map<String, Type> cache = new HashMap<>();"},
        {"pattern": "Strategy", "lab": "Lab 5", "cat": "Behavioral", "trigger": "Multiple interchangeable ALGORITHMS/POLICIES for one task; client picks/swaps at runtime", "java_signature": "context.execute(Strategy s)  OR  context.setStrategy(Strategy s)"},
    ],
    "confusable_pairs": [
        {
            "pair": "Decorator vs Strategy",
            "diff": "Decorator STACKS multiple behaviors on top of a base object (`new Sugar(new Milk(new Coffee()))` — all run!). Strategy CHOOSES ONE mutually exclusive algorithm (`cart.pay(new PaypalStrategy())` OR `CreditCardStrategy` — only one runs!).",
        },
        {
            "pair": "Adapter vs Facade",
            "diff": "Adapter wraps ONE existing incompatible class to match a Target interface the client ALREADY expects. Facade defines a BRAND-NEW simplified interface over a whole complex subsystem of multiple classes.",
        },
        {
            "pair": "Bridge vs Adapter",
            "diff": "Adapter is a retrofit applied AFTER classes exist because their interfaces don't match. Bridge is designed UPFRONT to separate two independent class hierarchies (Abstraction × Implementation).",
        },
        {
            "pair": "Decorator vs Proxy (Lab 4 Slide 15)",
            "diff": "Both use composition & delegation. Proxy manages the lifecycle of its service object itself with the same interface (access control/lazy init). Decorator composition is controlled by the client to stack enhanced behaviors.",
        },
        {
            "pair": "Bridge vs Strategy",
            "diff": "Bridge is STRUCTURAL and decouples TWO full inheritance hierarchies (`Car/Plane` × `Gas/Electric`). Strategy is BEHAVIORAL and swaps interchangeable algorithms inside ONE Context (`ShoppingCart` → `PayPal/CreditCard`).",
        },
    ],
}
