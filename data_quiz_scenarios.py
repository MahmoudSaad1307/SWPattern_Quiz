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
    {
        "id": "SC-13",
        "lab": 1,
        "difficulty": "Core",
        "title": "Online Shopping Users & Payment Methods (Lab 1 Hands-On)",
        "description": "Design an online shopping system supporting normal `User` and `VIPUser` (Inheritance). All users encapsulate `username`, `balance`, and a `password` (>= 8 chars). Users recharge their balance using a `PaymentMethod` interface (`CreditCard`, `Paypal`, `Cash`) switchable at runtime (Abstraction). `VIPUser` receives 50% extra balance on recharge (Polymorphism).",
        "correct_pattern": "oop_pillars",
        "why": "Combines all 4 OOP pillars from Lab 1: Encapsulation (`private password`, `isValidPassword`), Abstraction (`PaymentMethod`), Inheritance (`VIPUser extends User`), and Runtime Polymorphism (`@Override rechargeBalance`).",
        "wrong_reasons": {
            "singleton": "Multiple users exist; this is about modeling User + VIPUser with the 4 OOP pillars.",
            "strategy": "While PaymentMethod looks similar to Strategy, the problem explicitly tests Encapsulation, Inheritance, Abstraction, and Polymorphism together (Lab 1 Hands-On).",
        },
        "checklist": [
            "Interface `PaymentMethod` with `void pay(double amount)` + `CreditCard`, `Paypal`",
            "Base `User` with `private` password validated (`length() >= 8`), `protected double balance`",
            "`changePaymentMethod(PaymentMethod)` and `rechargeBalance(double amount)`",
            "`VIPUser extends User` overriding `rechargeBalance` with `amount * 1.5` via `super.rechargeBalance(...)`",
        ],
        "starter_code": """// Write PaymentMethod interface, User base class, VIPUser subclass, and Main
""",
        "solution_code": """interface PaymentMethod {
    void pay(double amount);
}

class CreditCard implements PaymentMethod {
    @Override public void pay(double amount) { System.out.println("Paid via CreditCard: " + amount); }
}

class Paypal implements PaymentMethod {
    @Override public void pay(double amount) { System.out.println("Paid via Paypal: " + amount); }
}

class User {
    private String username;
    private String password;
    private PaymentMethod paymentMethod;
    protected double balance;

    public User(String username, String password, PaymentMethod pm, double balance) {
        this.username = username;
        if (isValidPassword(password)) this.password = password;
        this.paymentMethod = pm;
        this.balance = balance;
    }

    private boolean isValidPassword(String p) { return p != null && p.length() >= 8; }
    public void changePaymentMethod(PaymentMethod pm) { this.paymentMethod = pm; }
    public void rechargeBalance(double amount) {
        paymentMethod.pay(amount);
        this.balance += amount;
    }
}

class VIPUser extends User {
    public VIPUser(String u, String p, PaymentMethod pm, double b) { super(u, p, pm, b); }
    @Override
    public void rechargeBalance(double amount) {
        super.rechargeBalance(amount * 1.5);
    }
}

public class Main {
    public static void main(String[] args) {
        User u = new User("Ali", "12345678", new CreditCard(), 100);
        User vip = new VIPUser("Omar", "password456", new Paypal(), 200);
        u.rechargeBalance(50);
        vip.rechargeBalance(100);
    }
}""",
    },
    {
        "id": "SC-14",
        "lab": 2,
        "difficulty": "Core",
        "title": "Refactor OrderProcessor for SOLID (Lab 2 Hands-On)",
        "description": "`OrderProcessor.processOrder(customerType, amount)` currently handles order processing, calculates Regular (10%) / Premium (20%) discounts using `if/else`, and directly creates `new EmailNotification()`. Refactor it to obey SRP, OCP, and DIP.",
        "correct_pattern": "solid_principles",
        "why": "Fixes 3 SOLID violations in Lab 2 Slides 34–41: SRP (separate discount & notification classes), OCP (replace `if/else` with `DiscountStrategy` interface), DIP (inject `DiscountStrategy` & `NotificationService` abstractions instead of `new EmailNotification()`).",
        "wrong_reasons": {
            "chain_of_responsibility": "We are refactoring SRP + OCP + DIP violations via dependency injection and interfaces, not forwarding requests along a handler chain.",
            "facade": "OrderProcessor is not just hiding a subsystem; it has tangled responsibilities and hardcoded concrete dependencies.",
        },
        "checklist": [
            "`DiscountStrategy` interface + `RegularCustomerDiscount` & `PremiumCustomerDiscount` (OCP)",
            "`NotificationService` interface + `EmailNotification` (DIP)",
            "`OrderProcessor` accepts both abstractions via constructor (DIP) and only orchestrates order processing (SRP)",
        ],
        "starter_code": """// Write DiscountStrategy, NotificationService, concrete classes, and refactored OrderProcessor
""",
        "solution_code": """public interface DiscountStrategy {
    double applyDiscount(double orderAmount);
}

public class RegularCustomerDiscount implements DiscountStrategy {
    @Override public double applyDiscount(double orderAmount) { return orderAmount * 0.90; }
}

public class PremiumCustomerDiscount implements DiscountStrategy {
    @Override public double applyDiscount(double orderAmount) { return orderAmount * 0.80; }
}

public interface NotificationService {
    void send(String message);
}

public class EmailNotification implements NotificationService {
    @Override public void send(String message) { System.out.println("Email: " + message); }
}

public class OrderProcessor {
    private final DiscountStrategy discountStrategy;
    private final NotificationService notificationService;

    public OrderProcessor(DiscountStrategy discountStrategy, NotificationService notificationService) {
        this.discountStrategy = discountStrategy;
        this.notificationService = notificationService;
    }

    public void processOrder(double orderAmount) {
        double finalAmount = discountStrategy.applyDiscount(orderAmount);
        notificationService.send("Order placed. Final amount: " + finalAmount);
    }
}""",
    },
    {
        "id": "SC-15",
        "lab": 2,
        "difficulty": "Core",
        "title": "Single Accountant User in Company System (Lab 2 Hands-On)",
        "description": "Your accounting system must ensure there is ONLY ONE `Accountant` object throughout the entire application lifetime (`firstName`, `lastName`, `salary`, and `info()`). External classes must NOT be able to call `new Accountant(...)`, and any two calls to retrieve the accountant must return the exact same instance.",
        "correct_pattern": "singleton",
        "why": "Enforcing a single sole instance globally while blocking external `new` with a `private` constructor and `public static getInstance()` = Singleton Pattern!",
        "wrong_reasons": {
            "flyweight": "Flyweight pools many distinct shared types in a HashMap by key; here there is strictly ONE sole instance of one class.",
            "prototype": "Prototype clones new copies of objects; Singleton forbids creating more than one instance.",
        },
        "checklist": [
            "`private static Accountant instance;` field",
            "`private Accountant(...)` constructor so `new` fails outside",
            "`public static Accountant getInstance()` with lazy initialization (`if (instance == null)`)",
            "`Main` verifies `a1 == a2` and calls `info()`",
        ],
        "starter_code": """// Write Accountant Singleton class and Main test
""",
        "solution_code": """public class Accountant {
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
        System.out.println(firstName + " " + lastName + " | Salary: " + salary);
    }
}

public class Main {
    public static void main(String[] args) {
        Accountant a1 = Accountant.getInstance();
        Accountant a2 = Accountant.getInstance();
        a1.info();
        System.out.println("Same instance? " + (a1 == a2));
    }
}""",
    },
    {
        "id": "SC-16",
        "lab": 2,
        "difficulty": "Medium",
        "title": "Electronics Store Device Cloning Registry (Lab 2 Hands-On)",
        "description": "An electronics store sells `Laptop` and `Tablet` devices that share heavy configuration fields (`manufacturer`, `screenSize`, `ram`, `os`, `capacity`, `price`, `quantity`), all `private`. Instead of passing 7+ arguments every time a customer orders, store default templates in a `Registry` and clone them, customizing only `manufacturer` or `quantity`.",
        "correct_pattern": "prototype",
        "why": "Copying pre-configured private-field objects from a `Registry` via `Cloneable` & `clone()` without calling `new` with full parameters = Prototype Pattern!",
        "wrong_reasons": {
            "builder": "Builder constructs objects step-by-step from scratch; here we clone already-built template instances.",
            "flyweight": "Customers mutate their cloned object's `manufacturer` and `quantity` independently — they need separate copies, not a shared immutable instance.",
        },
        "checklist": [
            "`abstract class Device implements Cloneable` with `clone()` calling `super.clone()`",
            "Concrete `Laptop` (with `keyboardType`) and `Tablet` subclasses",
            "`Registry` with `HashMap<String, Device>` + `getClone(String key)`",
            "`Client` clones `\"Laptop\"` (sets Lenovo) and `\"Tablet\"` (sets quantity 2)",
        ],
        "starter_code": """// Write Device (Cloneable), Laptop, Tablet, Registry, and Client
""",
        "solution_code": """import java.util.HashMap;

abstract class Device implements Cloneable {
    private String manufacturer, ram, os;
    private float price;
    private int quantity = 1;

    public Device(String manufacturer, String ram, String os, float price) {
        this.manufacturer = manufacturer;
        this.ram = ram;
        this.os = os;
        this.price = price;
    }

    public void setManufacturer(String m) { this.manufacturer = m; }
    public void setQuantity(int q) { this.quantity = q; }
    public void showTotalPrice() { System.out.println("Total: " + (price * quantity)); }

    @Override
    public Object clone() throws CloneNotSupportedException {
        return super.clone();
    }
}

class Laptop extends Device {
    private String keyboardType;
    public Laptop(String m, String r, String os, float p, String kb) {
        super(m, r, os, p);
        this.keyboardType = kb;
    }
}

class Tablet extends Device {
    public Tablet(String m, String r, String os, float p) { super(m, r, os, p); }
}

class Registry {
    private HashMap<String, Device> registry = new HashMap<>();
    public Registry() {
        registry.put("Laptop", new Laptop("Dell", "8 GB", "Windows", 33500, "Traditional"));
        registry.put("Tablet", new Tablet("Samsung", "4 GB", "Android", 10000));
    }
    public Device getClone(String key) {
        try { return (Device) registry.get(key).clone(); }
        catch (CloneNotSupportedException e) { return null; }
    }
}

public class Client {
    public static void main(String[] args) {
        Registry r = new Registry();
        Device laptop = r.getClone("Laptop");
        laptop.setManufacturer("Lenovo");
        laptop.showTotalPrice();

        Device tablet = r.getClone("Tablet");
        tablet.setQuantity(2);
        tablet.showTotalPrice();
    }
}""",
    },
    {
        "id": "SC-17",
        "lab": 3,
        "difficulty": "Core",
        "title": "Document File Factory & VIP Notification Creator (Lab 3)",
        "description": "Your app works with `File` objects (`open(String location)` and `delete()`), supporting `PDFFile` and `WordFile`. Client code must NOT contain scattered `new PDFFile()` / `new WordFile()` conditionals; instead ask a factory method/class to create the right `File` given its String type.",
        "correct_pattern": "factory_method",
        "why": "Centralizing/abstracting single-product instantiation (`File`) behind a creator/factory method so clients depend only on `File` = Factory Pattern (Simple Factory / Factory Method)!",
        "wrong_reasons": {
            "abstract_factory": "Only ONE product hierarchy (`File`) is created, not a family of multiple matching products.",
            "builder": "Files are created in one shot, not assembled step-by-step via a Director.",
        },
        "checklist": [
            "Abstract `File` with `open(String fileLocation)` and `delete()`",
            "Concrete `PDFFile extends File` and `WordFile extends File`",
            "`FileFactory` with `createFile(String type)` returning `File`",
            "Client calls `factory.createFile(\"PDF\")` without `new PDFFile()`",
        ],
        "starter_code": """// Write abstract File, PDFFile, WordFile, FileFactory, and Main
""",
        "solution_code": """abstract class File {
    public abstract void open(String fileLocation);
    public abstract void delete();
}

class PDFFile extends File {
    @Override public void open(String loc) { System.out.println("Opening PDF: " + loc); }
    @Override public void delete() { System.out.println("Deleting PDF"); }
}

class WordFile extends File {
    @Override public void open(String loc) { System.out.println("Opening Word: " + loc); }
    @Override public void delete() { System.out.println("Deleting Word"); }
}

class FileFactory {
    public File createFile(String type) {
        if ("PDF".equalsIgnoreCase(type)) return new PDFFile();
        if ("Word".equalsIgnoreCase(type)) return new WordFile();
        throw new IllegalArgumentException("Unknown type: " + type);
    }
}

public class Main {
    public static void main(String[] args) {
        FileFactory factory = new FileFactory();
        File f1 = factory.createFile("PDF");
        File f2 = factory.createFile("Word");
        f1.open("lab3.pdf");
        f2.open("notes.docx");
    }
}""",
    },
    {
        "id": "SC-18",
        "lab": 3,
        "difficulty": "Core",
        "title": "Cross-Platform GUI Families: Windows vs macOS (Lab 3)",
        "description": "A desktop UI framework renders `Button` and `Checkbox` controls for both Windows and macOS. Developers must NEVER accidentally mix a `WindowsButton` with a `MacCheckbox`, and switching OS themes must not require changing the `Application` class.",
        "correct_pattern": "abstract_factory",
        "why": "Creating entire FAMILIES of related/consistent products (`Button` + `Checkbox` for Windows vs Mac) through a single `GUIFactory` interface = Abstract Factory Pattern!",
        "wrong_reasons": {
            "factory_method": "Factory Method creates one single product type; here we coordinate a whole matching family (Button AND Checkbox).",
            "bridge": "Bridge decouples two existing hierarchies (`Shape × Renderer`), whereas Abstract Factory ensures consistent object family creation.",
        },
        "checklist": [
            "Abstract Products: `interface Button` and `interface Checkbox`",
            "Concrete Products: `WindowsButton`/`WindowsCheckbox`, `MacButton`/`MacCheckbox`",
            "Abstract Factory `interface GUIFactory` (`createButton()`, `createCheckbox()`)",
            "Concrete Factories: `WindowsFactory`, `MacFactory`",
            "Client `Application` accepts `GUIFactory` and renders both products",
        ],
        "starter_code": """// Write Button, Checkbox, concrete OS classes, GUIFactory, WindowsFactory, MacFactory, Application
""",
        "solution_code": """interface Button { void render(); }
interface Checkbox { void render(); }

class WindowsButton implements Button { public void render() { System.out.println("Windows Button"); } }
class WindowsCheckbox implements Checkbox { public void render() { System.out.println("Windows Checkbox"); } }
class MacButton implements Button { public void render() { System.out.println("Mac Button"); } }
class MacCheckbox implements Checkbox { public void render() { System.out.println("Mac Checkbox"); } }

interface GUIFactory {
    Button createButton();
    Checkbox createCheckbox();
}

class WindowsFactory implements GUIFactory {
    public Button createButton() { return new WindowsButton(); }
    public Checkbox createCheckbox() { return new WindowsCheckbox(); }
}

class MacFactory implements GUIFactory {
    public Button createButton() { return new MacButton(); }
    public Checkbox createCheckbox() { return new MacCheckbox(); }
}

class Application {
    private final Button button;
    private final Checkbox checkbox;
    public Application(GUIFactory factory) {
        this.button = factory.createButton();
        this.checkbox = factory.createCheckbox();
    }
    public void render() { button.render(); checkbox.render(); }
}

public class Main {
    public static void main(String[] args) {
        GUIFactory factory = new WindowsFactory();
        new Application(factory).render();
    }
}""",
    },
    {
        "id": "SC-19",
        "lab": 3,
        "difficulty": "Core",
        "title": "Pizza Restaurant Step-by-Step Assembly (Lab 3 Hands-On)",
        "description": "A pizza restaurant builds `Pizza` objects with three sequential steps: `dough`, `sauce`, and `topping`. A `Waiter` directs the assembly process so the exact same construction sequence creates either a `HawaiianPizza` (cross, mild, meat+pineapple) or a `SpicyPizza` (pan baked, hot, pepperoni+salami).",
        "correct_pattern": "builder",
        "why": "Step-by-step construction of a complex product (`Pizza`) separated from its representations (`Hawaiian` vs `Spicy`) under a Director (`Waiter`) = Builder Pattern!",
        "wrong_reasons": {
            "factory_method": "Factory constructs in one shot; Builder assembles parts step-by-step via `buildDough()`, `buildSauce()`, `buildTopping()`.",
            "decorator": "Decorator wraps an existing object dynamically; Builder constructs a new complex product incrementally.",
        },
        "checklist": [
            "Product `Pizza` with setters for `dough`, `sauce`, `topping`",
            "Abstract `PizzaBuilder` holding `protected Pizza pizza;`, `createNewPizzaProduct()`, `getPizza()`, and abstract `build*()` steps",
            "Concrete builders: `HawaiianPizzaBuilder`, `SpicyPizzaBuilder`",
            "Director `Waiter` with `setPizzaBuilder()` and `constructPizza()`",
        ],
        "starter_code": """// Write Pizza, PizzaBuilder, HawaiianPizzaBuilder, SpicyPizzaBuilder, Waiter, Main
""",
        "solution_code": """class Pizza {
    private String dough = "", sauce = "", topping = "";
    public void setDough(String d) { dough = d; }
    public void setSauce(String s) { sauce = s; }
    public void setTopping(String t) { topping = t; }
    public String toString() { return dough + " | " + sauce + " | " + topping; }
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
    public void buildDough() { pizza.setDough("cross"); }
    public void buildSauce() { pizza.setSauce("mild"); }
    public void buildTopping() { pizza.setTopping("meat+pineapple"); }
}

class SpicyPizzaBuilder extends PizzaBuilder {
    public void buildDough() { pizza.setDough("pan baked"); }
    public void buildSauce() { pizza.setSauce("hot"); }
    public void buildTopping() { pizza.setTopping("pepperoni+salami"); }
}

class Waiter {
    private PizzaBuilder pb;
    public void setPizzaBuilder(PizzaBuilder pb) { this.pb = pb; }
    public Pizza getPizza() { return pb.getPizza(); }
    public void constructPizza() {
        pb.createNewPizzaProduct();
        pb.buildDough();
        pb.buildSauce();
        pb.buildTopping();
    }
}

public class Main {
    public static void main(String[] args) {
        Waiter w = new Waiter();
        w.setPizzaBuilder(new HawaiianPizzaBuilder());
        w.constructPizza();
        System.out.println(w.getPizza());
    }
}""",
    },
    {
        "id": "SC-20",
        "lab": 3,
        "difficulty": "Core",
        "title": "Internet Access Filter Proxy (Lab 3 Hands-On)",
        "description": "You have a `RealInternet` class implementing `Internet { void connectTo(String host) throws Exception; }`. You must restrict access to banned websites (`abc.com`, `def.com`, etc.) so `connectTo` throws `Exception(\"Access Denied\")` before ever calling `RealInternet`, transparently to the `Client`.",
        "correct_pattern": "proxy",
        "why": "Providing a stand-in placeholder (`ProxyInternet`) with the SAME `Internet` interface that controls access and manages `RealInternet` before delegating = Proxy Pattern!",
        "wrong_reasons": {
            "decorator": "Decorator is stacked by the client to add features; Proxy manages `RealInternet` internally to guard access.",
            "adapter": "Both `ProxyInternet` and `RealInternet` already share the exact same `Internet` interface.",
        },
        "checklist": [
            "Interface `Internet { void connectTo(String serverhost) throws Exception; }`",
            "`RealInternet implements Internet`",
            "`ProxyInternet implements Internet` holding `private Internet internet = new RealInternet();` and `bannedSites` list",
            "Throws `Exception(\"Access Denied\")` if banned, otherwise delegates to `internet.connectTo(...)`",
        ],
        "starter_code": """// Write Internet interface, RealInternet, ProxyInternet, and Client main()
""",
        "solution_code": """import java.util.*;

interface Internet {
    void connectTo(String serverhost) throws Exception;
}

class RealInternet implements Internet {
    @Override
    public void connectTo(String serverhost) {
        System.out.println("Connecting to " + serverhost);
    }
}

class ProxyInternet implements Internet {
    private Internet internet = new RealInternet();
    private static final List<String> bannedSites = Arrays.asList("abc.com", "def.com", "ijk.com");

    @Override
    public void connectTo(String serverhost) throws Exception {
        if (bannedSites.contains(serverhost.toLowerCase())) {
            throw new Exception("Access Denied: " + serverhost);
        }
        internet.connectTo(serverhost);
    }
}

public class Client {
    public static void main(String[] args) {
        Internet net = new ProxyInternet();
        try {
            net.connectTo("youtube.com");
            net.connectTo("abc.com");
        } catch (Exception e) {
            System.out.println(e.getMessage());
        }
    }
}""",
    },
    {
        "id": "SC-21",
        "lab": 6,
        "difficulty": "Core",
        "title": "Purchase Approval Hierarchy Chain (Lab 6 Hands-On)",
        "description": "A company approves `Purchase(item, amount)` requests by threshold: `TeamLead` approves <= $1,000, `Manager` <= $10,000, `Director` <= $100,000, and anything larger prints `'Nobody can approve'`. New approval levels like `CFO` must be addable without modifying existing approvers or the client.",
        "correct_pattern": "chain_of_responsibility",
        "why": "Passing a request along a runtime-assembled chain of handlers (`successor`) where each decides whether to handle or forward = Chain of Responsibility!",
        "wrong_reasons": {
            "strategy": "Strategy picks one algorithm for the whole task; here requests propagate sequentially from handler to successor until one matches.",
            "state": "Handlers don't mutate an object's internal lifecycle state; they pass an external request along a linked chain.",
        },
        "checklist": [
            "Request class `Purchase` (`item`, `amount`)",
            "Abstract `Approver` with `private Approver successor;`, `setSuccessor(...)`, and template `approve(Purchase)`",
            "Concrete handlers `TeamLead`, `Manager`, `Director` implementing `canApprove` & `doApprove`",
            "Fallback printed when `successor == null`",
        ],
        "starter_code": """// Write Purchase, abstract Approver, TeamLead, Manager, Director, Main
""",
        "solution_code": """class Purchase {
    private final String item;
    private final double amount;
    Purchase(String item, double amount) { this.item = item; this.amount = amount; }
    double getAmount() { return amount; }
    public String toString() { return item + " ($" + amount + ")"; }
}

abstract class Approver {
    private Approver successor;
    Approver setSuccessor(Approver next) { this.successor = next; return next; }

    public final void approve(Purchase r) {
        if (canApprove(r)) doApprove(r);
        else if (successor != null) successor.approve(r);
        else System.out.println("Nobody can approve " + r);
    }

    abstract boolean canApprove(Purchase r);
    abstract void doApprove(Purchase r);
}

class TeamLead extends Approver {
    boolean canApprove(Purchase r) { return r.getAmount() <= 1_000; }
    void doApprove(Purchase r) { System.out.println("TeamLead approved " + r); }
}

class Manager extends Approver {
    boolean canApprove(Purchase r) { return r.getAmount() <= 10_000; }
    void doApprove(Purchase r) { System.out.println("Manager approved " + r); }
}

class Director extends Approver {
    boolean canApprove(Purchase r) { return r.getAmount() <= 100_000; }
    void doApprove(Purchase r) { System.out.println("Director approved " + r); }
}

public class Main {
    public static void main(String[] args) {
        Approver head = new TeamLead();
        head.setSuccessor(new Manager()).setSuccessor(new Director());
        head.approve(new Purchase("Mouse", 250));
        head.approve(new Purchase("Laptop", 4500));
        head.approve(new Purchase("Datacenter", 2_000_000));
    }
}""",
    },
    {
        "id": "SC-22",
        "lab": 6,
        "difficulty": "Core",
        "title": "Smart-Home Programmable Remote with Undo (Lab 6 Hands-On)",
        "description": "Build a 3-slot `RemoteControl` that triggers operations on a `Light` (on/off) and a ceiling `Fan` (set speed, e.g., 3) without `RemoteControl` knowing anything about `Light` or `Fan`. Pressing `undo()` must reverse the last command (including restoring the Fan's previous speed!).",
        "correct_pattern": "command",
        "why": "Encapsulating each action as a `Command` object (`execute()` + `undo()`) that decouples `RemoteControl` (Invoker) from `Light`/`Fan` (Receivers) = Command Pattern!",
        "wrong_reasons": {
            "memento": "Here we undo actions via polymorphic `Command.undo()` methods on Receivers, not private state snapshots of an Originator.",
            "mediator": "RemoteControl doesn't coordinate peer-to-peer interactions between Light and Fan; it triggers parameterized Command slots.",
        },
        "checklist": [
            "`interface Command { void execute(); void undo(); }`",
            "Receivers `Light` and `Fan` (with `getSpeed()` / `setSpeed()`)",
            "ConcreteCommands: `LightOn`, `LightOff`, `FanSpeed` (saving `previous` speed in `execute()`)",
            "Invoker `RemoteControl` holding `Command[] slots` and `Command last`",
        ],
        "starter_code": """// Write Command, Light, Fan, LightOn, FanSpeed, RemoteControl, Main
""",
        "solution_code": """interface Command {
    void execute();
    void undo();
}

class Light {
    void on()  { System.out.println("Light ON"); }
    void off() { System.out.println("Light OFF"); }
}

class Fan {
    private int speed = 0;
    int getSpeed() { return speed; }
    void setSpeed(int s) { speed = s; System.out.println("Fan speed " + s); }
}

class LightOn implements Command {
    private final Light light;
    LightOn(Light l) { this.light = l; }
    public void execute() { light.on(); }
    public void undo()    { light.off(); }
}

class FanSpeed implements Command {
    private final Fan fan;
    private final int speed;
    private int previous;
    FanSpeed(Fan f, int s) { this.fan = f; this.speed = s; }
    public void execute() { previous = fan.getSpeed(); fan.setSpeed(speed); }
    public void undo()    { fan.setSpeed(previous); }
}

class RemoteControl {
    private final Command[] slots = new Command[3];
    private Command last;
    void setCommand(int slot, Command c) { slots[slot] = c; }
    void press(int slot) { slots[slot].execute(); last = slots[slot]; }
    void undo() { if (last != null) { last.undo(); last = null; } }
}

public class Main {
    public static void main(String[] args) {
        RemoteControl rc = new RemoteControl();
        rc.setCommand(0, new LightOn(new Light()));
        rc.setCommand(1, new FanSpeed(new Fan(), 3));
        rc.press(0);
        rc.press(1);
        rc.undo();
    }
}""",
    },
    {
        "id": "SC-23",
        "lab": 6,
        "difficulty": "Medium",
        "title": "Login / Register Form Dialog Coordinator (Lab 6 Hands-On)",
        "description": "A form contains a `CheckBox` (`newUser`), `TextBox` fields (`user`, `pass`, `confirm`), and a `Button`. No widget may hold references to any other widget. When `newUser` is checked, `confirm` becomes visible and the button reads `'Register'`; the button is enabled only when inputs are valid.",
        "correct_pattern": "mediator",
        "why": "Replacing tangled many-to-many widget references with a central `DialogMediator` (`LoginDialog`) so colleagues only notify the mediator = Mediator Pattern!",
        "wrong_reasons": {
            "observer": "Observer broadcasts 1-to-many updates from one Subject; here multiple peer Colleagues interact bidirectionally through a central coordinator.",
            "facade": "Facade provides a simplified one-way entry point to a subsystem; here colleagues push `changed()` events into the Mediator.",
        },
        "checklist": [
            "Interface `DialogMediator { void widgetChanged(Widget w); }`",
            "Abstract `Widget` holding `protected final DialogMediator dialog;` + `changed()`",
            "Concrete widgets `CheckBox`, `TextBox`, `Button` with zero peer references",
            "ConcreteMediator `LoginDialog` implementing `widgetChanged` rules",
        ],
        "starter_code": """// Write DialogMediator, Widget, CheckBox, TextBox, Button, LoginDialog, Main
""",
        "solution_code": """interface DialogMediator {
    void widgetChanged(Widget w);
}

abstract class Widget {
    protected final DialogMediator dialog;
    Widget(DialogMediator d) { this.dialog = d; }
    protected void changed() { dialog.widgetChanged(this); }
}

class CheckBox extends Widget {
    boolean checked;
    CheckBox(DialogMediator d) { super(d); }
    void setChecked(boolean c) { checked = c; changed(); }
}

class TextBox extends Widget {
    String text = "";
    boolean visible = true;
    TextBox(DialogMediator d) { super(d); }
    void setText(String t) { text = t; changed(); }
}

class Button extends Widget {
    String label = "Login";
    boolean enabled = false;
    Button(DialogMediator d) { super(d); }
    void click() { System.out.println(enabled ? "-> " + label + " pressed" : "-> (disabled)"); }
}

class LoginDialog implements DialogMediator {
    final CheckBox newUser = new CheckBox(this);
    final TextBox user = new TextBox(this);
    final TextBox pass = new TextBox(this);
    final TextBox confirm = new TextBox(this);
    final Button button = new Button(this);

    LoginDialog() { confirm.visible = false; }

    public void widgetChanged(Widget w) {
        boolean reg = newUser.checked;
        confirm.visible = reg;
        button.label = reg ? "Register" : "Login";
        boolean ok = !user.text.isEmpty() && !pass.text.isEmpty();
        if (reg) ok &= pass.text.equals(confirm.text);
        button.enabled = ok;
    }
}

public class Main {
    public static void main(String[] args) {
        LoginDialog d = new LoginDialog();
        d.user.setText("alice");
        d.pass.setText("s3cret");
        d.button.click();
    }
}""",
    },
    {
        "id": "SC-24",
        "lab": 7,
        "difficulty": "Core",
        "title": "Text Editor Encapsulated Snapshots (Lab 7 Hands-On)",
        "description": "A text `Editor` maintains private `text` and `cursor` fields. A `History` class must store previous versions in a LIFO stack so the editor can undo back to earlier checkpoints, WITHOUT exposing `text` or `cursor` to `History` or any outside class.",
        "correct_pattern": "memento",
        "why": "Saving and restoring internal object state snapshots via an opaque `Memento` token stored by a Caretaker (`History`) without breaking encapsulation = Memento Pattern!",
        "wrong_reasons": {
            "command": "Command stores operations (`InsertCmd`, `DeleteCmd`); here the requirement explicitly asks to store opaque private state snapshots without exposing fields to `History`.",
            "prototype": "Prototype clones whole public-usable objects via `Registry`; Memento hides snapshot internals from the Caretaker.",
        },
        "checklist": [
            "`Editor` (Originator) with `private text`, `private cursor`, `save()`, and `restore(Memento)`",
            "Nested `static class Memento` inside `Editor` with `private final` fields & `private` constructor",
            "`History` (Caretaker) with `Deque<Editor.Memento>` `push()` and `pop()`",
        ],
        "starter_code": """// Write Editor (with nested static Memento), History, and Main
""",
        "solution_code": """import java.util.*;

class Editor {
    private String text = "";
    private int cursor = 0;

    void type(String s) {
        text = text.substring(0, cursor) + s + text.substring(cursor);
        cursor += s.length();
    }

    Memento save() { return new Memento(text, cursor); }
    void restore(Memento m) { text = m.text; cursor = m.cursor; }
    public String toString() { return "\\"" + text + "\\" cursor=" + cursor; }

    static class Memento {
        private final String text;
        private final int cursor;
        private Memento(String t, int c) { text = t; cursor = c; }
    }
}

class History {
    private final Deque<Editor.Memento> stack = new ArrayDeque<>();
    void push(Editor.Memento m) { stack.push(m); }
    Editor.Memento pop() { return stack.pop(); }
}

public class Main {
    public static void main(String[] args) {
        Editor ed = new Editor();
        History h = new History();
        h.push(ed.save());
        ed.type("Hello");
        h.push(ed.save());
        ed.type(" World");
        ed.restore(h.pop());
        System.out.println(ed);
    }
}""",
    },
    {
        "id": "SC-25",
        "lab": 7,
        "difficulty": "Core",
        "title": "Weather Station & Live Displays (Lab 7 Hands-On)",
        "description": "A `WeatherStation` measures temperature. Multiple displays (`CurrentDisplay`, `StatsDisplay` tracking min/max/avg) must automatically update whenever a new temperature arrives. Displays can subscribe (`attach`) or unsubscribe (`detach`) at runtime, and the station must NOT know concrete display classes.",
        "correct_pattern": "observer",
        "why": "One-to-many broadcast dependency where a `Subject` notifies attached `Observer`s automatically whenever its state changes = Observer Pattern!",
        "wrong_reasons": {
            "mediator": "Displays don't coordinate with each other; they independently subscribe to one Subject (`WeatherStation`).",
            "chain_of_responsibility": "All attached observers get notified, not stopped at the first handler.",
        },
        "checklist": [
            "`interface Observer { void update(); }`",
            "`abstract class Subject` with `attach`, `detach`, `notifyObservers`",
            "`WeatherStation extends Subject` updating `temperature` BEFORE calling `notifyObservers()`",
            "`CurrentDisplay` and `StatsDisplay` pulling `station.getTemperature()`",
        ],
        "starter_code": """// Write Observer, Subject, WeatherStation, CurrentDisplay, StatsDisplay, Main
""",
        "solution_code": """import java.util.*;

interface Observer { void update(); }

abstract class Subject {
    private final List<Observer> observers = new ArrayList<>();
    void attach(Observer o) { observers.add(o); }
    void detach(Observer o) { observers.remove(o); }
    protected void notifyObservers() {
        for (Observer o : observers) o.update();
    }
}

class WeatherStation extends Subject {
    private double temperature;
    double getTemperature() { return temperature; }
    void setTemperature(double t) {
        this.temperature = t;
        notifyObservers();
    }
}

class CurrentDisplay implements Observer {
    private final WeatherStation station;
    CurrentDisplay(WeatherStation s) { this.station = s; station.attach(this); }
    public void update() { System.out.println("Current: " + station.getTemperature() + " C"); }
}

class StatsDisplay implements Observer {
    private final WeatherStation station;
    private double min = Double.MAX_VALUE, max = -Double.MAX_VALUE, sum = 0;
    private int count = 0;
    StatsDisplay(WeatherStation s) { this.station = s; station.attach(this); }
    public void update() {
        double t = station.getTemperature();
        min = Math.min(min, t); max = Math.max(max, t); sum += t; count++;
        System.out.printf("Stats: min=%.1f max=%.1f avg=%.1f%n", min, max, sum / count);
    }
}

public class Main {
    public static void main(String[] args) {
        WeatherStation ws = new WeatherStation();
        CurrentDisplay cd = new CurrentDisplay(ws);
        new StatsDisplay(ws);
        ws.setTemperature(21.5);
        ws.detach(cd);
        ws.setTemperature(18.0);
    }
}""",
    },
    {
        "id": "SC-26",
        "lab": 7,
        "difficulty": "Core",
        "title": "Vending Machine Lifecycle Modes (Lab 7 Hands-On)",
        "description": "A `VendingMachine` reacts differently to `insertCoin()` and `pressButton()` depending on whether it is in `NoCoin`, `HasCoin`, or `SoldOut` mode. Eliminate the repeated `if/else` state checks in every method and let each state trigger transitions automatically when items sell out.",
        "correct_pattern": "state",
        "why": "Encapsulating each internal mode (`NoCoin`, `HasCoin`, `SoldOut`) in its own `State` class and letting states transition the Context via `vm.setState(...)` = State Pattern!",
        "wrong_reasons": {
            "strategy": "Strategy swaps an independent algorithm chosen by the client; here the VendingMachine transitions internally across lifecycle states (`NoCoin -> HasCoin -> SoldOut`).",
            "chain_of_responsibility": "Only the single active `state` executes — requests are not passed along a chain.",
        },
        "checklist": [
            "`interface State { void insertCoin(); void pressButton(); }`",
            "`VendingMachine` holding `noCoin`, `hasCoin`, `soldOut`, `state`, `setState(State)`, delegating `insertCoin()` & `pressButton()`",
            "`NoCoin`, `HasCoin`, `SoldOut` calling `vm.setState(...)` on transitions",
        ],
        "starter_code": """// Write State, VendingMachine, NoCoin, HasCoin, SoldOut, Main
""",
        "solution_code": """interface State {
    void insertCoin();
    void pressButton();
}

class VendingMachine {
    final State noCoin = new NoCoin(this);
    final State hasCoin = new HasCoin(this);
    final State soldOut = new SoldOut(this);
    private State state;
    private int stock;

    VendingMachine(int stock) {
        this.stock = stock;
        this.state = stock > 0 ? noCoin : soldOut;
    }

    void insertCoin()  { state.insertCoin(); }
    void pressButton() { state.pressButton(); }
    void setState(State s) { state = s; }
    int getStock()         { return stock; }
    void release() { System.out.println("*clunk* dispensed"); stock--; }
}

class NoCoin implements State {
    private final VendingMachine vm;
    NoCoin(VendingMachine vm) { this.vm = vm; }
    public void insertCoin()  { System.out.println("Coin accepted"); vm.setState(vm.hasCoin); }
    public void pressButton() { System.out.println("Insert a coin first"); }
}

class HasCoin implements State {
    private final VendingMachine vm;
    HasCoin(VendingMachine vm) { this.vm = vm; }
    public void insertCoin()  { System.out.println("Coin already inserted"); }
    public void pressButton() {
        vm.release();
        vm.setState(vm.getStock() > 0 ? vm.noCoin : vm.soldOut);
    }
}

class SoldOut implements State {
    private final VendingMachine vm;
    SoldOut(VendingMachine vm) { this.vm = vm; }
    public void insertCoin()  { System.out.println("Sold out: coin returned"); }
    public void pressButton() { System.out.println("Sold out"); }
}

public class Main {
    public static void main(String[] args) {
        VendingMachine vm = new VendingMachine(1);
        vm.pressButton();
        vm.insertCoin();
        vm.pressButton();
        vm.insertCoin();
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
    {
        "id": "CB-13",
        "pattern": "OOP Pillars",
        "lab": 1,
        "title": "Calling Superclass Method in VIPUser",
        "snippet": "class VIPUser extends User {\n    @Override\n    public void rechargeBalance(double amount) {\n        ________.rechargeBalance(amount * 1.5);\n    }\n}",
        "prompt": "Fill the keyword that calls the parent User's rechargeBalance() method (Lab 1 Slide 47):",
        "answers": ["super"],
        "hint": "Refers to the superclass.",
        "explanation": "`super.rechargeBalance(...)` invokes the base `User` implementation instead of infinitely recursing on `VIPUser`.",
    },
    {
        "id": "CB-14",
        "pattern": "Abstract vs Interface",
        "lab": 1,
        "title": "Downcasting Upcast Reference",
        "snippet": "Parent upcasting = new Child();\nChild downCasting = (________) upcasting;\ndownCasting.display_child();",
        "prompt": "Fill the type inside the cast parentheses to access Child-specific methods (Lab 1 Slide 32):",
        "answers": ["Child"],
        "hint": "Cast down to the subclass name.",
        "explanation": "Downcasting `(Child) upcasting` restores access to subclass methods like `display_child()`.",
    },
    {
        "id": "CB-15",
        "pattern": "SOLID",
        "lab": 2,
        "title": "LSP-Compliant Document Hierarchy",
        "snippet": "class ReadOnlyDocument { public void open() {} }\nclass WritableDocument ________ ReadOnlyDocument {\n    public void save() {}\n}",
        "prompt": "Fill the keyword so WritableDocument specializes ReadOnlyDocument without breaking LSP (Lab 2 Slide 20):",
        "answers": ["extends"],
        "hint": "Class-to-class inheritance.",
        "explanation": "`WritableDocument extends ReadOnlyDocument` adds `save()` only where saving is valid.",
    },
    {
        "id": "CB-16",
        "pattern": "Singleton",
        "lab": 2,
        "title": "Blocking External Singleton Instantiation",
        "snippet": "public class Accountant {\n    private static Accountant instance;\n    ________ Accountant() {}\n    public static Accountant getInstance() { ... }\n}",
        "prompt": "Which access modifier must go on the Singleton constructor so external `new` fails to compile?",
        "answers": ["private"],
        "hint": "Prevents access from outside the class.",
        "explanation": "A `private` constructor guarantees no code outside `Accountant` can instantiate a second copy.",
    },
    {
        "id": "CB-17",
        "pattern": "Prototype",
        "lab": 2,
        "title": "Java Cloning Contract",
        "snippet": "public abstract class Device ________ Cloneable {\n    @Override\n    public Object clone() throws CloneNotSupportedException {\n        return super.clone();\n    }\n}",
        "prompt": "Fill the keyword connecting `Device` to Java's `Cloneable` interface (Lab 2 Slide 79):",
        "answers": ["implements"],
        "hint": "Cloneable is an interface.",
        "explanation": "A class MUST `implements Cloneable`, otherwise `super.clone()` throws `CloneNotSupportedException`.",
    },
    {
        "id": "CB-18",
        "pattern": "Factory Method",
        "lab": 3,
        "title": "VIPUser Overriding Factory Method",
        "snippet": "class VIPUser extends User {\n    @Override\n    public ________ createNotification(String type, String msg) {\n        if (type.equals(\"Email\")) return new VIPEmailNotification(msg);\n        return new VIPSMSNotification(msg);\n    }\n}",
        "prompt": "What abstract base return type must `createNotification` declare so `User` works polymorphically (Lab 3 Slide 17)?",
        "answers": ["Notification"],
        "hint": "Parent class of EmailNotification and VIPEmailNotification.",
        "explanation": "Factory Method returns the abstract Product type (`Notification`) so client code stays decoupled from concrete classes.",
    },
    {
        "id": "CB-19",
        "pattern": "Abstract Factory",
        "lab": 3,
        "title": "Client Accepting Abstract Factory",
        "snippet": "class Application {\n    private final Button button;\n    private final Checkbox checkbox;\n    public Application(________ factory) {\n        button = factory.createButton();\n        checkbox = factory.createCheckbox();\n    }\n}",
        "prompt": "What Abstract Factory interface does `Application` depend on (Lab 3 Slide 34)?",
        "answers": ["GUIFactory"],
        "hint": "Common interface implemented by WindowsFactory and MacFactory.",
        "explanation": "`Application` accepts `GUIFactory`, keeping it independent of Windows vs macOS concrete factories.",
    },
    {
        "id": "CB-20",
        "pattern": "Builder",
        "lab": 3,
        "title": "Waiter Director Construction Order",
        "snippet": "public void constructPizza() {\n    pizzaBuilder.________();\n    pizzaBuilder.buildDough();\n    pizzaBuilder.buildSauce();\n    pizzaBuilder.buildTopping();\n}",
        "prompt": "Which method on `PizzaBuilder` initializes a fresh `Pizza` before building its parts (Lab 3 Slide 59)?",
        "answers": ["createNewPizzaProduct"],
        "hint": "Exact method name in `PizzaBuilder`.",
        "explanation": "`pizzaBuilder.createNewPizzaProduct()` creates `pizza = new Pizza()` before calling `buildDough()`, `buildSauce()`, and `buildTopping()`.",
    },
    {
        "id": "CB-21",
        "pattern": "Proxy",
        "lab": 3,
        "title": "Proxy Implementing Real Service Interface",
        "snippet": "public class ProxyInternet implements ________ {\n    private Internet internet = new RealInternet();\n    public void connectTo(String host) throws Exception { ... }\n}",
        "prompt": "Which interface must `ProxyInternet` implement to substitute transparently for `RealInternet` (Lab 3 Slide 71)?",
        "answers": ["Internet"],
        "hint": "Same interface implemented by RealInternet.",
        "explanation": "Proxy MUST implement the same interface (`Internet`) as the real service object.",
    },
    {
        "id": "CB-22",
        "pattern": "Chain of Responsibility",
        "lab": 6,
        "title": "Forwarding Request to Successor",
        "snippet": "if (canApprove(r)) {\n    doApprove(r);\n} else if (________ != null) {\n    successor.approve(r);\n}",
        "prompt": "What field name on `Approver` points to the next handler in the chain (Lab 6 Slide 22)?",
        "answers": ["successor"],
        "hint": "The next Approver in the chain.",
        "explanation": "Each handler stores a single `successor` reference and forwards unhandled requests to `successor.approve(r)`.",
    },
    {
        "id": "CB-23",
        "pattern": "Command",
        "lab": 6,
        "title": "Saving Previous State in DeleteCmd",
        "snippet": "public void execute() {\n    ________ = doc.delete(pos, len);\n}\npublic void undo() {\n    doc.insert(pos, deleted);\n}",
        "prompt": "What field stores the removed substring during `execute()` so `undo()` can restore it (Lab 6 Slide 45)?",
        "answers": ["deleted"],
        "hint": "Matches the argument passed to `doc.insert(pos, ...)`.",
        "explanation": "`DeleteCmd` remembers `deleted` inside `execute()` so `undo()` can insert the exact text back.",
    },
    {
        "id": "CB-24",
        "pattern": "Command",
        "lab": 6,
        "title": "Clearing Redo History on New Action",
        "snippet": "void run(Command c) {\n    c.execute();\n    undoStack.push(c);\n    redoStack.________();\n}",
        "prompt": "Which `Deque` method wipes the redo stack when a fresh command executes (Lab 6 Slide 46)?",
        "answers": ["clear"],
        "hint": "Removes all elements from `redoStack`.",
        "explanation": "Executing a brand-new command invalidates any previous redo branch, so `redoStack.clear()` is called.",
    },
    {
        "id": "CB-25",
        "pattern": "Mediator",
        "lab": 6,
        "title": "Colleague Notifying the Mediator",
        "snippet": "abstract class Widget {\n    protected final DialogMediator dialog;\n    protected void changed() {\n        dialog.widgetChanged(________);\n    }\n}",
        "prompt": "What Java keyword passes the current widget reference to `dialog.widgetChanged(...)` (Lab 6 Slide 63)?",
        "answers": ["this"],
        "hint": "Reference to the current Widget instance.",
        "explanation": "Each colleague passes `this` to `dialog.widgetChanged(this)` so the mediator knows which widget changed.",
    },
    {
        "id": "CB-26",
        "pattern": "Memento",
        "lab": 7,
        "title": "Encapsulating Memento Inside Editor",
        "snippet": "class Editor {\n    static class Memento {\n        ________ final String text;\n        private Memento(String t) { text = t; }\n    }\n}",
        "prompt": "Which access modifier keeps Memento fields accessible to `Editor` yet hidden from `History` (Lab 7 Slide 23)?",
        "answers": ["private"],
        "hint": "Enclosing class `Editor` can still access `private` members of its nested class!",
        "explanation": "In Java, an outer class (`Editor`) can read `private` fields of its nested `static class Memento`, while outside classes (`History`) cannot.",
    },
    {
        "id": "CB-27",
        "pattern": "Observer",
        "lab": 7,
        "title": "Updating State Before Notifying Observers",
        "snippet": "void setTemperature(double t) {\n    this.temperature = t;\n    ________();\n}",
        "prompt": "Which protected `Subject` method broadcasts updates to all attached observers (Lab 7 Slide 45)?",
        "answers": ["notifyObservers"],
        "hint": "Defined in `abstract class Subject`.",
        "explanation": "`WeatherStation` sets `this.temperature = t;` first, then calls `notifyObservers()` so pull-model observers read the new value.",
    },
    {
        "id": "CB-28",
        "pattern": "State",
        "lab": 7,
        "title": "Transitioning Between VendingMachine States",
        "snippet": "public void insertCoin() {\n    System.out.println(\"Coin accepted\");\n    vm.________(vm.hasCoin);\n}",
        "prompt": "Which method on `VendingMachine` switches its current state object (Lab 7 Slide 63)?",
        "answers": ["setState"],
        "hint": "Replaces the `state` field inside `VendingMachine`.",
        "explanation": "Concrete states trigger explicit transitions by calling `vm.setState(vm.hasCoin)`.",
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
    {
        "id": "Q19",
        "lab": 1,
        "pattern": "OOP Pillars",
        "q": "In Java, is Method Overloading possible by changing ONLY the return type of a method (Lab 1 Slide 26)?",
        "options": [
            "Yes, return type alone distinguishes overloaded methods",
            "No, parameter list (number or data types of arguments) must differ",
            "Only inside abstract classes",
            "Only when using @Override",
        ],
        "ans": 1,
        "explanation": "Lab 1 Slide 26: Method Overloading in Java is NOT possible by changing the return type alone; parameters must differ.",
    },
    {
        "id": "Q20",
        "lab": 1,
        "pattern": "Abstract vs Interface",
        "q": "Which statement accurately compares an `abstract class` and an `interface` in Java (Lab 1 Slide 42)?",
        "options": [
            "A class can inherit multiple abstract classes, but only one interface",
            "An interface can contain instance data fields and private methods",
            "A class can `implements` multiple interfaces, whereas it can `extends` only one abstract class",
            "Abstract classes can be instantiated directly using `new`",
        ],
        "ans": 2,
        "explanation": "Lab 1 Slide 42: Java supports implementing multiple interfaces, while extending at most one class (abstract or concrete). Interfaces hold constants, not instance data fields.",
    },
    {
        "id": "Q21",
        "lab": 2,
        "pattern": "SOLID",
        "q": "`ReadOnlyDocument extends Document` overrides `save()` to throw `UnsupportedOperationException`. Which SOLID principle does this violate (Lab 2 Slide 18)?",
        "options": [
            "Single Responsibility Principle (SRP)",
            "Liskov Substitution Principle (LSP)",
            "Dependency Inversion Principle (DIP)",
            "Singleton Principle",
        ],
        "ans": 1,
        "explanation": "Lab 2 Slides 15–20: Subtypes must be substitutable for base types without breaking client assumptions (`Project.saveAll()`).",
    },
    {
        "id": "Q22",
        "lab": 2,
        "pattern": "SOLID",
        "q": "Splitting a monolithic `Printer` interface (`print`, `scan`, `fax`) into `Printable`, `Scannable`, and `Faxable` applies which principle (Lab 2 Slide 25)?",
        "options": [
            "Interface Segregation Principle (ISP)",
            "Open/Closed Principle (OCP)",
            "Liskov Substitution Principle (LSP)",
            "Single Responsibility Principle (SRP)",
        ],
        "ans": 0,
        "explanation": "ISP states that clients (`SimplePrinter`) should not be forced to depend on methods they do not use (`scan`, `fax`).",
    },
    {
        "id": "Q23",
        "lab": 2,
        "pattern": "SOLID",
        "q": "In Lab 2's `OrderProcessor` refactoring, replacing `new EmailNotification()` inside `OrderProcessor` with a constructor-injected `NotificationService` interface satisfies:",
        "options": [
            "Interface Segregation Principle (ISP)",
            "Liskov Substitution Principle (LSP)",
            "Dependency Inversion Principle (DIP)",
            "Prototype Pattern",
        ],
        "ans": 2,
        "explanation": "DIP: High-level modules (`OrderProcessor`) and low-level details (`EmailNotification`) both depend on an abstraction (`NotificationService`).",
    },
    {
        "id": "Q24",
        "lab": 2,
        "pattern": "Singleton",
        "q": "What happens if a client tries to write `new SingleObject()` when the Singleton constructor is `private` (Lab 2 Slide 61)?",
        "options": [
            "It returns the existing instance automatically",
            "Compile-time error: the constructor is not visible",
            "Runtime NullPointerException",
            "It creates a second clone",
        ],
        "ans": 1,
        "explanation": "Lab 2 Slide 61: Making the constructor `private` triggers a compile-time error if external code tries `new SingleObject()`.",
    },
    {
        "id": "Q25",
        "lab": 2,
        "pattern": "Prototype",
        "q": "What happens in Java if you call `super.clone()` on a class that does NOT implement `Cloneable` (Lab 2 Slide 71)?",
        "options": [
            "It silently returns null",
            "It throws `CloneNotSupportedException`",
            "It performs a deep copy automatically",
            "It converts the class to a Singleton",
        ],
        "ans": 1,
        "explanation": "Lab 2 Slide 71: A class must implement `java.lang.Cloneable`; otherwise `Object.clone()` throws `CloneNotSupportedException`.",
    },
    {
        "id": "Q26",
        "lab": 3,
        "pattern": "Factory Method",
        "q": "What is another name for the Factory Method Pattern, and how does `VIPUser` use it in Lab 3 Slide 17?",
        "options": [
            "Virtual Constructor — `VIPUser` overrides `createNotification()` to return VIP notifications",
            "Token Pattern — `VIPUser` clones a HashMap entry",
            "Policy Pattern — `VIPUser` replaces `Collections.sort`",
            "Wrapper Pattern — `VIPUser` wraps `SMSNotifier`",
        ],
        "ans": 0,
        "explanation": "Lab 3 Slides 7 & 17: Factory Method (Virtual Constructor) lets subclasses (`VIPUser`) override the creation method to pick concrete products.",
    },
    {
        "id": "Q27",
        "lab": 3,
        "pattern": "Abstract Factory",
        "q": "What is the main DISADVANTAGE of the Abstract Factory Pattern (Lab 3 Slide 37)?",
        "options": [
            "Clients become tightly coupled to concrete classes",
            "Adding a new product type (e.g., `TextField`) requires modifying `GUIFactory` and EVERY concrete factory",
            "Products from the same factory are inconsistent",
            "You cannot switch between Windows and Mac families",
        ],
        "ans": 1,
        "explanation": "Lab 3 Slide 37: Adding a new product family is easy, but adding a new product type forces changes to the abstract factory interface and all concrete factories.",
    },
    {
        "id": "Q28",
        "lab": 3,
        "pattern": "Builder",
        "q": "In Lab 3 Slide 52, why is it better to place `getProduct()` / `BuildMealObject()` in the abstract `Builder` class rather than each Concrete Builder?",
        "options": [
            "Because interfaces cannot have concrete fields",
            "To avoid duplicating the same method in every Concrete Builder (like `KidsMealBuilder` and `BigMacMealBuilder`)",
            "Because the Director is not allowed to call Concrete Builders",
            "To make the object a Singleton",
        ],
        "ans": 1,
        "explanation": "Lab 3 Slide 52: Putting shared product retrieval in the abstract Builder prevents duplication and simplifies adding new builders.",
    },
    {
        "id": "Q29",
        "lab": 3,
        "pattern": "Proxy",
        "q": "In `ProxyInternet` (Lab 3 Slide 71), what does `connectTo(serverhost)` do when `serverhost` is in `bannedSites`?",
        "options": [
            "Creates a clone of `RealInternet`",
            "Throws `Exception(\"Access Denied\")` without calling `RealInternet.connectTo()`",
            "Forwards the request to a successor handler",
            "Switches the state to `SoldOut`",
        ],
        "ans": 1,
        "explanation": "Proxy controls access to `RealInternet`: if the host is banned, it rejects the request with `Access Denied` before delegating.",
    },
    {
        "id": "Q30",
        "lab": 6,
        "pattern": "Chain of Responsibility",
        "q": "In the Purchase Approval lab (Lab 6 Slide 24), what happens when a `Datacenter ($2,000,000)` request exceeds `Director`'s $100,000 limit?",
        "options": [
            "It loops back to `TeamLead`",
            "It falls off the end of the chain (`successor == null`) and prints 'Nobody can approve' — illustrating that receipt isn't guaranteed",
            "The client catches a `CloneNotSupportedException`",
            "`Approver` automatically creates a `CFO` class",
        ],
        "ans": 1,
        "explanation": "Lab 6 Slides 17 & 22: Chain of Responsibility does not guarantee receipt; when `successor == null`, the request ends unhandled.",
    },
    {
        "id": "Q31",
        "lab": 6,
        "pattern": "Chain of Responsibility",
        "q": "Why does `Approver.setSuccessor(Approver next)` return `next` in Lab 6 Slide 22?",
        "options": [
            "To enable fluent chaining: `a.setSuccessor(b).setSuccessor(c)`",
            "Because Java forbids void setters",
            "To store commands in an undo stack",
            "To prevent null pointers in HashMap",
        ],
        "ans": 0,
        "explanation": "Returning `next` allows building the entire chain cleanly in one chained statement.",
    },
    {
        "id": "Q32",
        "lab": 6,
        "pattern": "Command",
        "q": "In the Smart-Home Remote (Lab 6 Slide 39), why does `FanSpeed` store `private int previous;` inside `execute()`?",
        "options": [
            "So `RemoteControl` can inspect `Fan` internals",
            "So `undo()` can restore the fan to whatever speed it had before `execute()` ran",
            "To share speed across all fans via Flyweight",
            "To clear the redo stack",
        ],
        "ans": 1,
        "explanation": "Lab 6 Slide 41: `FanSpeed` saves the previous speed before changing it so `undo()` can restore it accurately.",
    },
    {
        "id": "Q33",
        "lab": 6,
        "pattern": "Command",
        "q": "In the Text Editor Undo/Redo lab (Lab 6 Slide 46), what happens to `redoStack` when the user runs a brand-new command (`ed.run(new InsertCmd(...))`)?",
        "options": [
            "It is pushed onto `undoStack` too",
            "It is cleared (`redoStack.clear()`), so calling `redo()` afterward does nothing",
            "It executes all commands inside `redoStack`",
            "It converts commands into Mementos",
        ],
        "ans": 1,
        "explanation": "Lab 6 Slides 46–48: Running a fresh action invalidates future redo history (`redoStack.clear()`).",
    },
    {
        "id": "Q34",
        "lab": 6,
        "pattern": "Mediator",
        "q": "How does the Mediator pattern transform object communication in a complex form like `LoginDialog` (Lab 6 Slide 51)?",
        "options": [
            "Turns one-to-many into many-to-many",
            "Turns many-to-many peer connections into one-to-many via the Mediator, so colleagues never reference each other directly",
            "Replaces all classes with a single Singleton",
            "Passes requests along a linked list of widgets",
        ],
        "ans": 1,
        "explanation": "Lab 6 Slides 51 & 58: Colleagues only know the Mediator (`dialog.widgetChanged(this)`), eliminating direct peer coupling.",
    },
    {
        "id": "Q35",
        "lab": 6,
        "pattern": "Mediator",
        "q": "What is the primary liability (drawback) of the Mediator Pattern (Lab 6 Slide 59)?",
        "options": [
            "Colleagues become tightly coupled to each other",
            "It centralizes control, so the ConcreteMediator can grow into a complex, hard-to-maintain monolith",
            "Requests are never guaranteed to be handled",
            "It breaks encapsulation of Mementos",
        ],
        "ans": 1,
        "explanation": "Lab 6 Slide 59: Trading interaction complexity for centralized logic can make the ConcreteMediator overly complex.",
    },
    {
        "id": "Q36",
        "lab": 7,
        "pattern": "Memento",
        "q": "In the Memento pattern, what is the difference between the 'wide interface' and the 'narrow interface' (Lab 7 Slides 9 & 13)?",
        "options": [
            "Originator sees the wide interface (can read/restore all Memento state); Caretaker sees only the narrow interface (opaque token, cannot read inside)",
            "Caretaker sees the wide interface; Originator sees the narrow interface",
            "Client sees both interfaces; Memento sees neither",
            "Wide interface uses HashMap; narrow interface uses ArrayList",
        ],
        "ans": 0,
        "explanation": "Lab 7 Slides 9 & 13: Only `Originator` (`Editor`) can access the private snapshot fields; `Caretaker` (`History`) only stores and returns opaque tokens.",
    },
    {
        "id": "Q37",
        "lab": 7,
        "pattern": "Memento",
        "q": "Why does `Editor` define `Memento` as a `static class` nested inside `Editor` with `private` fields and a `private` constructor (Lab 7 Slide 23)?",
        "options": [
            "So `History` can mutate `text` directly",
            "In Java, an outer class (`Editor`) can access `private` members of its nested class while `History` cannot — preserving encapsulation",
            "Because Java forbids non-nested classes in behavioral patterns",
            "To make `Editor` a Singleton",
        ],
        "ans": 1,
        "explanation": "Lab 7 Slides 18 & 26: A nested class with `private` members gives Java's equivalent of wide access to `Editor` and zero field access to `History`.",
    },
    {
        "id": "Q38",
        "lab": 7,
        "pattern": "Observer",
        "q": "In the Weather Station Pull Model (Lab 7 Slide 45), why MUST `setTemperature(double t)` assign `this.temperature = t;` BEFORE calling `notifyObservers()`?",
        "options": [
            "Because `notifyObservers()` resets `temperature` to 0",
            "So when observers pull `station.getTemperature()` inside `update()`, they read the NEW temperature instead of stale data",
            "To avoid `CloneNotSupportedException`",
            "Because `attach()` only works after `setTemperature()`",
        ],
        "ans": 1,
        "explanation": "Lab 7 Slide 45: State must be updated before calling `notifyObservers()` so pull-model observers stay consistent with the subject.",
    },
    {
        "id": "Q39",
        "lab": 7,
        "pattern": "Observer",
        "q": "In Lab 7 Slide 47, what happens after `ws.detach(cd); ws.setTemperature(18.0);`?",
        "options": [
            "Both `CurrentDisplay` and `StatsDisplay` print 18.0",
            "Only `StatsDisplay` updates and prints; `CurrentDisplay` stays silent",
            "A runtime exception is thrown",
            "`WeatherStation` deletes `StatsDisplay` too",
        ],
        "ans": 1,
        "explanation": "Lab 7 Slide 48: Detaching `cd` removes it from `Subject.observers`, so only remaining attached observers are notified.",
    },
    {
        "id": "Q40",
        "lab": 7,
        "pattern": "State",
        "q": "In `VendingMachine` (Lab 7 Slide 63), which class decides the transition from `HasCoin` to `NoCoin` vs `SoldOut`?",
        "options": [
            "The `Main` client via an `if/else` block",
            "`HasCoin` itself, calling `vm.setState(vm.noCoin)` or `vm.setState(vm.soldOut)` depending on `vm.getStock()`",
            "`VendingMachine.pressButton()` using a `switch` statement",
            "`SoldOut` constructor",
        ],
        "ans": 1,
        "explanation": "Lab 7 Slides 63 & 65: `VendingMachine` has NO `if/else` on state; ConcreteState subclasses trigger transitions via `vm.setState(...)`.",
    },
    {
        "id": "Q41",
        "lab": 7,
        "pattern": "State",
        "q": "What is the key conceptual difference between State (Lab 7) and Strategy (Lab 5)?",
        "options": [
            "State has no Context class; Strategy has a Context",
            "In Strategy, the client selects one independent algorithm from outside; in State, behavior varies automatically as internal state transitions (`NoCoin -> HasCoin -> SoldOut`)",
            "State is Structural; Strategy is Creational",
            "Strategy uses `private` constructors; State uses `Cloneable`",
        ],
        "ans": 1,
        "explanation": "State models internal lifecycle modes where states often know and transition to successor states; Strategy swaps independent interchangeable algorithms chosen by the client.",
    },
    {
        "id": "Q42",
        "lab": 6,
        "pattern": "Command",
        "q": "Comparing Lab 6's three patterns (Slide 68): Which pattern turns a request into an object to support undo/redo & queues, vs passing along handlers, vs centralizing peer communication?",
        "options": [
            "Command (undo/queues) | Chain of Responsibility (handlers) | Mediator (centralize peers)",
            "Mediator (undo/queues) | Command (handlers) | Chain of Responsibility (centralize peers)",
            "Memento (undo/queues) | Observer (handlers) | State (centralize peers)",
            "Proxy (undo/queues) | Adapter (handlers) | Bridge (centralize peers)",
        ],
        "ans": 0,
        "explanation": "Lab 6 Slide 68: Chain of Responsibility passes requests along handlers; Command wraps requests as objects for undo/queues; Mediator centralizes peer interaction.",
    },
]

DECISION_GUIDE = {
    "quick_matrix": [
        {"pattern": "OOP 4 Pillars", "lab": "Lab 1", "cat": "Foundation", "trigger": "Hide private fields + validate, abstract contracts, `extends` reuse, Overloading vs Overriding & Casting", "java_signature": "class VIPUser extends User { @Override void recharge(double a) { super.recharge(a*1.5); } }"},
        {"pattern": "Abstract vs Interface", "lab": "Lab 1", "cat": "Foundation", "trigger": "Share fields/concrete methods (1 parent) vs multiple-inheritance pure behavior contract", "java_signature": "abstract class Shape { ... }   vs   interface Printable { void print(); }"},
        {"pattern": "SOLID Principles", "lab": "Lab 2", "cat": "Foundation", "trigger": "Refactor god class (SRP), type `if/else` (OCP), throwing subclass (LSP), fat interface (ISP), hardcoded `new` (DIP)", "java_signature": "OrderProcessor(DiscountStrategy d, NotificationService n) // SRP + OCP + DIP"},
        {"pattern": "Singleton", "lab": "Lab 2", "cat": "Creational", "trigger": "Strictly ONE sole instance across the app; block external `new`; global `getInstance()`", "java_signature": "private Singleton() {}  +  public static Singleton getInstance()"},
        {"pattern": "Prototype", "lab": "Lab 2", "cat": "Creational", "trigger": "Clone pre-configured objects from a `Registry` (`HashMap`) instead of costly creation from scratch", "java_signature": "implements Cloneable { public Object clone() throws CloneNotSupportedException }"},
        {"pattern": "Factory Method", "lab": "Lab 3", "cat": "Creational", "trigger": "Hide `new` conditionals for ONE product type; let subclasses override creation ('Virtual Constructor')", "java_signature": "Notification createNotification(String type, String msg)"},
        {"pattern": "Abstract Factory", "lab": "Lab 3", "cat": "Creational", "trigger": "Create entire FAMILIES of matching/consistent products (e.g., Windows vs Mac UI controls)", "java_signature": "interface GUIFactory { Button createButton(); Checkbox createCheckbox(); }"},
        {"pattern": "Builder", "lab": "Lab 3", "cat": "Creational", "trigger": "Build complex object step-by-step via Director (`Waiter`); avoid telescoping/overloaded constructors", "java_signature": "director.setBuilder(b); director.construct(); Product p = b.getProduct();"},
        {"pattern": "Proxy", "lab": "Lab 3", "cat": "Structural", "trigger": "Substitute/placeholder with SAME interface controlling access, caching, or blocking (`ProxyInternet`)", "java_signature": "class ProxyInternet implements Internet { private Internet real = new RealInternet(); }"},
        {"pattern": "Decorator", "lab": "Lab 4", "cat": "Structural", "trigger": "Add/stack optional features dynamically at runtime; avoid subclass combinations; Open-Closed Principle", "java_signature": "abstract class XDecorator implements X { protected X wrapped; }"},
        {"pattern": "Facade", "lab": "Lab 4", "cat": "Structural", "trigger": "Hide complex multi-class subsystem behind ONE simple entry-point class (`Keeper` / `Operator`)", "java_signature": "class Facade { private SubA a; private SubB b; public void simpleAction() {...} }"},
        {"pattern": "Adapter", "lab": "Lab 4", "cat": "Structural", "trigger": "Two INCOMPATIBLE interfaces (legacy / 3rd-party / unit conversion) must work together", "java_signature": "class MyAdapter implements Target { private Adaptee old; }"},
        {"pattern": "Bridge", "lab": "Lab 5", "cat": "Structural", "trigger": "TWO independent hierarchies (Entity × Behavior) varying separately; avoid M × N classes", "java_signature": "abstract class Abstraction { protected Implementor impl; }"},
        {"pattern": "Flyweight", "lab": "Lab 5", "cat": "Structural", "trigger": "Millions of objects hurting RAM; split shared Intrinsic state (`HashMap` cache) vs unique Extrinsic state", "java_signature": "static Map<String, Type> cache = new HashMap<>();"},
        {"pattern": "Strategy", "lab": "Lab 5", "cat": "Behavioral", "trigger": "Multiple interchangeable ALGORITHMS/POLICIES for one task; client picks/swaps at runtime", "java_signature": "context.execute(Strategy s)  OR  context.setStrategy(Strategy s)"},
        {"pattern": "Chain of Responsibility", "lab": "Lab 6", "cat": "Behavioral", "trigger": "Pass request along a chain of handlers (`successor`); each handles or forwards (`Approver`)", "java_signature": "if (canHandle(r)) process(r); else if (successor != null) successor.handle(r);"},
        {"pattern": "Command", "lab": "Lab 6", "cat": "Behavioral", "trigger": "Encapsulate request as first-class object (`execute` + `undo`) for undo/redo stacks, queues, macros", "java_signature": "interface Command { void execute(); void undo(); }"},
        {"pattern": "Mediator", "lab": "Lab 6", "cat": "Behavioral", "trigger": "Centralize many-to-many peer interactions (`Dialog` widgets, chat room) into ONE coordinator", "java_signature": "protected void changed() { mediator.widgetChanged(this); }"},
        {"pattern": "Memento", "lab": "Lab 7", "cat": "Behavioral", "trigger": "Save/restore private state snapshots without breaking encapsulation (`Originator` + `Caretaker`)", "java_signature": "static class Memento { private final String text; private Memento(...) {} }"},
        {"pattern": "Observer", "lab": "Lab 7", "cat": "Behavioral", "trigger": "One-to-many broadcast: Subject updates state then calls `notifyObservers()` (`attach`/`detach`)", "java_signature": "void setState(x) { this.state = x; notifyObservers(); }"},
        {"pattern": "State", "lab": "Lab 7", "cat": "Behavioral", "trigger": "Object alters behavior when internal state changes; states call `context.setState(...)` to transition", "java_signature": "void pressButton() { state.pressButton(); } // state calls vm.setState(next)"},
    ],
    "confusable_pairs": [
        {
            "pair": "State vs Strategy",
            "diff": "Same UML shape, different intent: Strategy lets the CLIENT pick/swap one independent algorithm (`PaypalStrategy` vs `CreditCardStrategy`) — strategies don't know each other. State lets a Context (`VendingMachine`) change behavior across internal lifecycle modes (`NoCoin -> HasCoin -> SoldOut`) where states trigger `setState(...)` transitions.",
        },
        {
            "pair": "Memento vs Command (Undo)",
            "diff": "Command encapsulates an ACTION (`execute()` / `undo()` on a Receiver like `InsertCmd`/`DeleteCmd`). Memento encapsulates a STATE SNAPSHOT (`save()` / `restore()`) so a Caretaker (`History`) stores backups without ever reading private fields.",
        },
        {
            "pair": "Mediator vs Observer",
            "diff": "Observer does 1-to-many broadcast from one Subject to independent Observers (`WeatherStation -> Displays`). Mediator coordinates 2-way interactive rules among peer Colleagues (`CheckBox`, `TextBox`, `Button`) so colleagues never reference each other.",
        },
        {
            "pair": "Factory Method vs Abstract Factory vs Builder",
            "diff": "Factory Method creates ONE product type via an overridden method. Abstract Factory creates a FAMILY of matching products (`Button + Checkbox`). Builder assembles ONE complex object STEP-BY-STEP under a Director (`Waiter`).",
        },
        {
            "pair": "Decorator vs Proxy (Lab 3 & Lab 4)",
            "diff": "Both wrap an object with the same interface. Proxy manages the real service's lifecycle/access/caching itself (`ProxyInternet` creates `RealInternet`). Decorator wrapping/stacking is controlled by the client (`new RedShapeDecorator(new Circle())`) to add behaviors.",
        },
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
            "pair": "LSP vs ISP (SOLID Lab 2)",
            "diff": "LSP is violated when a subclass breaks parent contract expectations (e.g., `ReadOnlyDocument extends Document` throwing on `save()`). ISP is violated when a fat interface forces implementers to define unused methods (e.g., `SimplePrinter` forced to implement `scan()`/`fax()`).",
        },
    ],
}
