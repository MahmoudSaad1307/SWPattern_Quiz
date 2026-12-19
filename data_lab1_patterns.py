# data_lab1_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 1: OOP Concepts Review

LAB1_PATTERNS = [
    {
        "id": "oop_pillars",
        "lab": 1,
        "name": "OOP 4 Pillars",
        "category": "Foundation",
        "icon": "🏛️",
        "color": "cyan",
        "tagline": "Encapsulation, Abstraction, Inheritance, and Polymorphism — the four object-oriented foundations behind every design pattern.",
        "when_to_spot": [
            "Encapsulation: Private fields + public getters/setters or validation methods (e.g., hiding `balance` or validating `password.length() >= 8`).",
            "Abstraction: Hiding implementation details behind an `abstract class` or `interface` (`Shape.calculateArea()`, `PaymentMethod.pay()`).",
            "Inheritance: Reusing common attributes/methods via `extends` and `super(...)` (e.g., `Car extends Transport`, `VIPUser extends User`).",
            "Polymorphism: Compile-time Overloading (same name, different params) vs Runtime Overriding (`Parent p = new Child(); p.method()`).",
        ],
        "key_notes": [
            "Encapsulation decouples interface from implementation: changing internal rules (like bank withdrawal fees) does not break callers.",
            "Method Overloading CANNOT differ by return type alone — parameter count or types must differ.",
            "Upcasting (`Parent p = new Child();`) is always allowed, but only Parent's methods are visible at compile time; overridden methods dispatch dynamically at runtime.",
            "Downcasting (`Child c = (Child) p;`) unlocks Child-specific methods (`display_child()`), but requires `p` to actually point to a `Child` instance.",
        ],
        "blueprint_steps": [
            "1. Encapsulate fields as `private` (or `protected` for subclasses) and validate changes in setters/methods.",
            "2. Extract shared contracts into an `interface` or `abstract class` (e.g., `abstract class Shape`, `interface PaymentMethod`).",
            "3. Reuse shared state & behavior in parent classes and specialize via `extends` + `super(...)`.",
            "4. Override parent methods with `@Override` for runtime polymorphism, and program against parent/interface references.",
        ],
        "skeleton_code": """// 1. Abstraction via Interface
interface PaymentMethod {
    void pay(double amount);
}

// 2. Encapsulation + Inheritance Base Class
class User {
    private String username;
    private String password;
    private PaymentMethod paymentMethod;
    protected double balance;

    public User(String username, String password, PaymentMethod pm, double balance) {
        this.username = username;
        this.password = password;
        this.paymentMethod = pm;
        this.balance = balance;
    }

    public void rechargeBalance(double amount) {
        paymentMethod.pay(amount);
        this.balance += amount;
    }
}

// 3. Inheritance + Runtime Polymorphism (Overriding)
class VIPUser extends User {
    public VIPUser(String u, String p, PaymentMethod pm, double b) {
        super(u, p, pm, b);
    }

    @Override
    public void rechargeBalance(double amount) {
        super.rechargeBalance(amount * 1.5); // 50% VIP bonus
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 1 Hands-On: Online Shopping Website (All 4 Pillars)",
                "problem": "Support Normal and VIP users (Inheritance), encapsulate Username/Balance/Password >= 8 chars (Encapsulation), switch PaymentMethod at runtime via an interface (Abstraction), and give VIP users 50% extra recharge balance (Polymorphism).",
                "code": """interface PaymentMethod {
    void pay(double amount);
}

class CreditCard implements PaymentMethod {
    @Override
    public void pay(double amount) {
        System.out.println("Payment using credit card: " + amount);
    }
}

class Paypal implements PaymentMethod {
    @Override
    public void pay(double amount) {
        System.out.println("Payment using paypal: " + amount);
    }
}

class Cash implements PaymentMethod {
    @Override
    public void pay(double amount) {
        System.out.println("Payment using cash: " + amount);
    }
}

class User {
    private String username;
    private String password;
    private PaymentMethod paymentMethod;
    protected double balance;

    public User(String username, String password, PaymentMethod paymentMethod, double balance) {
        this.username = username;
        if (isValidPassword(password)) {
            this.password = password;
        } else {
            System.out.println("Invalid password. Password must be at least 8 characters.");
        }
        this.paymentMethod = paymentMethod;
        this.balance = balance;
    }

    private boolean isValidPassword(String password) {
        return password != null && password.length() >= 8;
    }

    public String getUsername() { return username; }
    public double getBalance() { return balance; }

    public void changePassword(String newPassword) {
        if (isValidPassword(newPassword)) {
            this.password = newPassword;
            System.out.println("Password changed successfully.");
        } else {
            System.out.println("Invalid password. Password must be at least 8 characters.");
        }
    }

    public void changePaymentMethod(PaymentMethod newPaymentMethod) {
        this.paymentMethod = newPaymentMethod;
        System.out.println("Payment method updated.");
    }

    public void rechargeBalance(double amount) {
        paymentMethod.pay(amount);
        this.balance += amount;
    }
}

class VIPUser extends User {
    public VIPUser(String username, String password, PaymentMethod paymentMethod, double balance) {
        super(username, password, paymentMethod, balance);
    }

    @Override
    public void rechargeBalance(double amount) {
        double extraBalance = amount * 1.5;
        super.rechargeBalance(extraBalance);
    }
}

public class OnlineShoppingWebsite {
    public static void main(String[] args) {
        PaymentMethod visaCard = new CreditCard();
        User normalUser = new User("Ali", "123456789", visaCard, 100.0);

        PaymentMethod paypal = new Paypal();
        User vipUser = new VIPUser("Omar", "password456", paypal, 200.0);

        normalUser.rechargeBalance(50.0);
        vipUser.rechargeBalance(100.0);
        normalUser.changePassword("newpassword");
        normalUser.changePaymentMethod(paypal);
    }
}""",
            },
            {
                "title": "Lab 1 Examples: Upcasting, Downcasting & Overloading",
                "problem": "Demonstrate static polymorphism (Overloading), dynamic dispatch (Upcasting), and accessing subclass-only methods via Downcasting.",
                "code": """class Parent {
    void display() { System.out.println("Parent"); }
}

class Child extends Parent {
    @Override
    void display() { System.out.println("Child"); }
    void display_child() { System.out.println("Display child"); }
}

class Addition {
    public int sum(int a, int b) { return a + b; }
    public int sum(int a, int b, int c) { return a + b + c; }
}

public class CastingDemo {
    public static void main(String[] args) {
        Parent upcasting = new Child();
        upcasting.display();       // Prints "Child" (Runtime Polymorphism)
        // upcasting.display_child(); // Compile error without downcasting!

        Child downCasting = (Child) upcasting;
        downCasting.display_child(); // Prints "Display child"
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Overloading vs Overriding", "content": "Overloading = Compile-Time/Static Polymorphism (same class, same method name, different parameter list). Overriding = Runtime/Dynamic Polymorphism (subclass redefines superclass method with same signature)."},
            {"title": "Upcasting vs Downcasting", "content": "Upcasting (`Parent p = new Child()`) is always safe & implicit, calling overridden methods dynamically. Downcasting (`Child c = (Child) p`) casts back to a subtype to access child-specific methods."},
            {"title": "Encapsulation Benefit", "content": "Hiding fields as `private` and exposing methods/getters/setters lets you change internal logic (e.g., withdrawal charges or validation) without breaking callers."},
        ],
    },
    {
        "id": "abstract_vs_interface",
        "lab": 1,
        "name": "Abstract Class vs Interface",
        "category": "Foundation",
        "icon": "⚖️",
        "color": "violet",
        "tagline": "Know when to share code and state with an `abstract class` (`extends`) vs define pure multiple-inheritance contracts with an `interface` (`implements`).",
        "when_to_spot": [
            "Abstract Class: Subclasses share common fields (instance variables), constructors, or default concrete methods (`extends`, single inheritance only).",
            "Interface: Unrelated classes need a shared capability/contract, or a class needs multiple inheritance (`implements A, B`).",
            "Exam question asks: 'Can an interface have instance fields or constructors?' -> NO (only `public static final` constants).",
            "Exam question asks: 'How many abstract classes vs interfaces can a Java class inherit?' -> 1 abstract class, multiple interfaces.",
        ],
        "key_notes": [
            "Abstract Class can have instance variables, constructors, concrete methods, and access modifiers (`private`, `protected`, `public`).",
            "Interface methods are implicitly `public abstract` (pre-Java 8 style taught in Lab 1), and fields are implicitly `public static final` constants.",
            "Neither an `abstract class` nor an `interface` can be instantiated directly with `new`.",
            "Use Abstract Class for 'IS-A' with shared state/code; use Interface for 'CAN-DO' capabilities across hierarchies.",
        ],
        "blueprint_steps": [
            "1. Check if subclasses share state/fields or concrete helper methods -> choose `abstract class`.",
            "2. Check if unrelated classes need a common contract or multiple roles -> choose `interface`.",
            "3. In `abstract class`, declare shared fields + concrete methods + `abstract` methods without bodies.",
            "4. In `interface`, declare method signatures and `public static final` constants only.",
        ],
        "skeleton_code": """// Abstract Class: shared state + concrete method + abstract contract
abstract class Shape {
    protected String color;
    public Shape(String color) { this.color = color; }
    public String getColor() { return color; }
    public abstract double calculateArea();
}

// Interface: pure capability contract (supports multiple implementation)
interface Printable {
    int MAX_DPI = 600; // implicitly public static final
    void print();      // implicitly public abstract
}

class Circle extends Shape implements Printable {
    private double radius;
    public Circle(String color, double radius) {
        super(color);
        this.radius = radius;
    }
    @Override public double calculateArea() { return Math.PI * radius * radius; }
    @Override public void print() { System.out.println("Circle area=" + calculateArea()); }
}""",
        "slide_examples": [
            {
                "title": "Lab 1 Slides 12–13: Abstract Shape Hierarchy",
                "problem": "Create an `abstract class Shape` with `calculateArea()` and concrete `Circle` and `Rectangle` subclasses, then compute total area polymorphically in a `List<Shape>`.",
                "code": """import java.util.*;

abstract class Shape {
    public abstract double calculateArea();
}

class Circle extends Shape {
    private double radius;
    public Circle(double radius) { this.radius = radius; }

    @Override
    public double calculateArea() {
        return Math.PI * radius * radius;
    }
}

class Rectangle extends Shape {
    private double width, height;
    public Rectangle(double width, double height) {
        this.width = width;
        this.height = height;
    }

    @Override
    public double calculateArea() {
        return width * height;
    }
}

public class Main {
    public static void main(String[] args) {
        List<Shape> shapesList = new ArrayList<>();
        shapesList.add(new Circle(10));
        shapesList.add(new Rectangle(10, 20));

        double totalArea = 0;
        for (Shape shape : shapesList) {
            totalArea += shape.calculateArea();
        }
        System.out.println("Total Area = " + totalArea);
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Multiple Inheritance in Java", "content": "A Java class can `extends` ONLY ONE class (abstract or concrete), but it can `implements` MULTIPLE interfaces."},
            {"title": "Fields & Modifiers Comparison", "content": "Abstract classes can contain instance fields and any access modifier (`private`, `protected`, `public`). Interfaces can only contain `public static final` constants, and methods are implicitly `public`."},
            {"title": "Instantiation Rule", "content": "Neither an `abstract class` nor an `interface` can be instantiated directly — only concrete subclasses/implementations can be instantiated with `new`."},
        ],
    },
]
