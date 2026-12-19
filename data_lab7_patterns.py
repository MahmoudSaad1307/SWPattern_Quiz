# data_lab7_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 7: Memento, Observer, State (Behavioral Patterns II)

LAB7_PATTERNS = [
    {
        "id": "memento",
        "lab": 7,
        "name": "Memento Pattern",
        "category": "Behavioral",
        "icon": "📸",
        "color": "cyan",
        "tagline": "Capture and externalize an object's internal state as an opaque snapshot without violating encapsulation so it can be restored later.",
        "when_to_spot": [
            "Need checkpoints, rollback, or undo snapshots of an object's private state (`text`, `cursor`, `playerHealth`) WITHOUT making fields public or exposing getters.",
            "A Caretaker (`History`) stores snapshots in a stack, but MUST NOT be able to read or modify what is inside a snapshot.",
            "In Java, Originator (`Editor`) defines a nested `static class Memento` with `private final` fields and `private` constructor.",
            "Trigger words: 'snapshot', 'without breaking encapsulation', 'Originator / Caretaker / Memento', 'wide vs narrow interface'.",
        ],
        "key_notes": [
            "3 Participants: Originator (`Editor` creates & restores Mementos), Memento (`Editor.Memento` holds private snapshot), Caretaker (`History` stores Mementos safely without inspecting them).",
            "Also known as Token (GoF p. 283).",
            "Wide vs Narrow interface: Originator has full access (wide interface); Caretaker only holds an opaque token (narrow interface).",
            "Memento vs Command: Command encapsulates an ACTION (`execute`/`undo`) as an object; Memento encapsulates a STATE SNAPSHOT (`save`/`restore`) without breaking encapsulation.",
        ],
        "blueprint_steps": [
            "1. Create `Originator` (`Editor`) with `private` state fields (`text`, `cursor`), `save()` returning a `Memento`, and `restore(Memento m)`.",
            "2. Inside `Originator`, define `static class Memento` with `private final` fields and a `private` constructor — only `Originator` can read/create it!",
            "3. Create `Caretaker` (`History`) holding a `Deque<Editor.Memento>` stack with `push(m)` and `pop()`.",
            "4. Client saves checkpoints into `History` and passes popped mementos back to `editor.restore(...)`.",
        ],
        "skeleton_code": """import java.util.*;

class Originator {
    private String state = "";
    public void setState(String s) { this.state = s; }
    public Memento save() { return new Memento(state); }
    public void restore(Memento m) { this.state = m.state; }

    // Nested Memento: private fields protect encapsulation!
    static class Memento {
        private final String state;
        private Memento(String s) { this.state = s; }
    }
}

class Caretaker {
    private final Deque<Originator.Memento> stack = new ArrayDeque<>();
    public void push(Originator.Memento m) { stack.push(m); }
    public Originator.Memento pop() { return stack.pop(); }
}""",
        "slide_examples": [
            {
                "title": "Lab 7 Slides 21–26 Hands-On 1: Text Editor Snapshots",
                "problem": "`Editor` holds private `text` and `cursor`. `History` stores snapshots in a LIFO stack without being able to read or mutate `text` or `cursor`.",
                "code": """import java.util.*;

class Editor { // Originator
    private String text = "";
    private int cursor = 0;

    void type(String s) {
        text = text.substring(0, cursor) + s + text.substring(cursor);
        cursor += s.length();
    }

    Memento save() {
        return new Memento(text, cursor);
    }

    void restore(Memento m) {
        text = m.text;
        cursor = m.cursor;
    }

    @Override
    public String toString() {
        return "\\"" + text + "\\" cursor=" + cursor;
    }

    // Only Editor can look inside Memento (wide interface)
    static class Memento {
        private final String text;
        private final int cursor;

        private Memento(String t, int c) {
            text = t;
            cursor = c;
        }
    }
}

class History { // Caretaker (narrow interface)
    private final Deque<Editor.Memento> stack = new ArrayDeque<>();
    void push(Editor.Memento m) { stack.push(m); }
    Editor.Memento pop() { return stack.pop(); }
}

public class Main {
    public static void main(String[] args) {
        Editor editor = new Editor();
        History history = new History();

        history.push(editor.save());
        editor.type("Hello");
        System.out.println(editor);

        history.push(editor.save());
        editor.type(" World");
        System.out.println(editor);

        history.push(editor.save());
        editor.type("!!!"); // unsaved
        System.out.println(editor);

        System.out.println("-- undo --");
        editor.restore(history.pop());
        System.out.println(editor);
        editor.restore(history.pop());
        System.out.println(editor);
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Memento 3 Participants", "content": "Originator (creates & restores snapshots), Memento (opaque snapshot), Caretaker (stores Mementos safely without reading inside them)."},
            {"title": "Wide vs Narrow Interface in Java", "content": "Implement `Memento` as a `static class` nested inside `Originator` with `private final` fields and a `private` constructor so only `Originator` can access its internals."},
            {"title": "Memento Liability", "content": "If the Originator copies huge mutable graphs often, Mementos can consume significant RAM/time (always bound history size or deep-copy mutable fields)."},
        ],
    },
    {
        "id": "observer",
        "lab": 7,
        "name": "Observer Pattern",
        "category": "Behavioral",
        "icon": "📡",
        "color": "emerald",
        "tagline": "Define a one-to-many dependency so when one Subject changes state, all subscribed Observers are notified and updated automatically.",
        "when_to_spot": [
            "One data source (`WeatherStation`, stock ticker, YouTube channel) must automatically update multiple displays/subscribers (`CurrentDisplay`, `StatsDisplay`, `Alarm`).",
            "Subscribers can subscribe (`attach`) and unsubscribe (`detach`) dynamically at runtime.",
            "Subject must NOT know concrete observer classes — only the `Observer` interface (`update()`).",
            "Trigger words: 'one-to-many', 'notify all dependents', 'attach / detach', 'Publish-Subscribe', 'WeatherStation'.",
        ],
        "key_notes": [
            "4 Participants: Subject (`attach`, `detach`, `notifyObservers`), ConcreteSubject (`WeatherStation`), Observer (`update()`), ConcreteObservers (`CurrentDisplay`, `StatsDisplay`).",
            "Also known as Dependents or Publish-Subscribe (GoF p. 293).",
            "Pull Model (Lab 7 Hands-on): `update()` takes NO arguments; observers hold a reference to `WeatherStation` and pull `station.getTemperature()`.",
            "CRITICAL ORDER: ConcreteSubject MUST update its internal state FIRST, and THEN call `notifyObservers()` so observers read the new state!",
        ],
        "blueprint_steps": [
            "1. Define `interface Observer { void update(); }`.",
            "2. Create `abstract class Subject` holding `List<Observer> observers`, with `attach(o)`, `detach(o)`, and `protected void notifyObservers()`.",
            "3. Create `ConcreteSubject` (`WeatherStation extends Subject`) storing state; setter updates state first, then calls `notifyObservers()`.",
            "4. Create `ConcreteObserver` classes implementing `Observer`, registering with `station.attach(this)`, and pulling state inside `update()`.",
        ],
        "skeleton_code": """import java.util.*;

interface Observer {
    void update();
}

abstract class Subject {
    private final List<Observer> observers = new ArrayList<>();
    public void attach(Observer o) { observers.add(o); }
    public void detach(Observer o) { observers.remove(o); }
    protected void notifyObservers() {
        for (Observer o : observers) o.update();
    }
}

class ConcreteSubject extends Subject {
    private int value;
    public int getValue() { return value; }
    public void setValue(int v) {
        this.value = v;      // 1. Update state first
        notifyObservers();   // 2. Notify all observers
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 7 Slides 42–48 Hands-On 1: Weather Station (Pull Model)",
                "problem": "`WeatherStation` measures temperature. `CurrentDisplay` prints the latest reading and `StatsDisplay` computes min/max/avg. Observers attach dynamically, pull data on `update()`, and stop receiving updates after `detach()`.",
                "code": """import java.util.*;

interface Observer {
    void update();
}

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
        notifyObservers(); // state changed first, then notify
    }
}

class CurrentDisplay implements Observer {
    private final WeatherStation station;

    CurrentDisplay(WeatherStation s) {
        station = s;
        station.attach(this);
    }

    public void update() {
        System.out.println("Current: " + station.getTemperature() + " C");
    }
}

class StatsDisplay implements Observer {
    private final WeatherStation station;
    private double min = Double.MAX_VALUE;
    private double max = -Double.MAX_VALUE;
    private double sum;
    private int count;

    StatsDisplay(WeatherStation s) {
        station = s;
        station.attach(this);
    }

    public void update() {
        double t = station.getTemperature();
        min = Math.min(min, t);
        max = Math.max(max, t);
        sum += t;
        count++;
        System.out.printf("Stats: min=%.1f max=%.1f avg=%.1f%n", min, max, sum / count);
    }
}

public class Main {
    public static void main(String[] args) {
        WeatherStation ws = new WeatherStation();
        CurrentDisplay cd = new CurrentDisplay(ws);
        new StatsDisplay(ws);

        ws.setTemperature(21.5);
        ws.setTemperature(25.0);
        ws.detach(cd); // unsubscribe CurrentDisplay
        ws.setTemperature(18.0);
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Pull Model vs Push Model", "content": "In the Pull Model (Lab 7), `update()` has no parameters and each ConcreteObserver queries `subject.getState()`. In Push, Subject passes data directly into `update(data)`."},
            {"title": "Subject Coupling Advantage", "content": "Subject knows ONLY the `Observer` interface — never concrete observer classes — enabling runtime `attach()`/`detach()` and broadcast updates."},
            {"title": "Critical Order in ConcreteSubject", "content": "Always update the Subject's state BEFORE calling `notifyObservers()`, otherwise observers pull stale data!"},
        ],
    },
    {
        "id": "state",
        "lab": 7,
        "name": "State Pattern",
        "category": "Behavioral",
        "icon": "🚦",
        "color": "amber",
        "tagline": "Allow an object to alter its behavior when its internal state changes — the object appears to change its class by delegating to State objects.",
        "when_to_spot": [
            "An object (`VendingMachine`, `TCPConnection`, `Order`) behaves differently depending on its current state (`NoCoin`, `HasCoin`, `SoldOut`).",
            "Without State, EVERY method has the same repeated `if (state == NO_COIN) ... else if (state == HAS_COIN) ...` chain.",
            "States themselves perform explicit transitions via `context.setState(context.hasCoin)`.",
            "Trigger words: 'alter behavior when internal state changes', 'appears to change its class', 'explicit state transitions', 'VendingMachine'.",
        ],
        "key_notes": [
            "3 Participants: Context (`VendingMachine`), State interface (`State`), ConcreteStates (`NoCoin`, `HasCoin`, `SoldOut`).",
            "Also known as Objects for States (GoF p. 305).",
            "The Context has ZERO `if/else` on state — it simply delegates every method (`state.insertCoin()`, `state.pressButton()`).",
            "State vs Strategy: Strategy swaps ONE chosen algorithm from outside (client picks Paypal vs CreditCard, strategies don't know each other). State models lifecycle modes where states trigger transitions (`NoCoin -> HasCoin -> SoldOut`) automatically.",
        ],
        "blueprint_steps": [
            "1. Create `interface State` declaring all state-dependent operations (`insertCoin()`, `pressButton()`).",
            "2. Create `Context` (`VendingMachine`) instantiating/holding the state objects, a `current` `State` reference, `setState(State s)`, and delegating calls to `state.method()`.",
            "3. Create ConcreteState classes (`NoCoin`, `HasCoin`, `SoldOut`) holding a back-reference to `Context` (`vm`) so they can act AND call `vm.setState(...)`.",
            "4. Client interacts only with `Context`; transitions happen automatically inside the states.",
        ],
        "skeleton_code": """interface State {
    void handle();
}

class Context {
    final State stateA = new ConcreteStateA(this);
    final State stateB = new ConcreteStateB(this);
    private State current = stateA;

    public void setState(State s) { this.current = s; }
    public void request() { current.handle(); }
}

class ConcreteStateA implements State {
    private final Context ctx;
    ConcreteStateA(Context c) { this.ctx = c; }
    public void handle() {
        System.out.println("Handling in A -> switching to B");
        ctx.setState(ctx.stateB);
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 7 Slides 60–65 Hands-On 1: Vending Machine",
                "problem": "A `VendingMachine` reacts differently to `insertCoin()` and `pressButton()` across `NoCoin`, `HasCoin`, and `SoldOut` states without `if/else` chains in `VendingMachine`.",
                "code": """interface State {
    void insertCoin();
    void pressButton();
}

class VendingMachine { // Context
    final State noCoin = new NoCoin(this);
    final State hasCoin = new HasCoin(this);
    final State soldOut = new SoldOut(this);
    private State state;
    private int stock;

    VendingMachine(int stock) {
        this.stock = stock;
        state = stock > 0 ? noCoin : soldOut;
    }

    void insertCoin()  { state.insertCoin(); }
    void pressButton() { state.pressButton(); }
    void setState(State s) { state = s; }
    int getStock()         { return stock; }

    void release() {
        System.out.println("  *clunk* dispensed");
        stock--;
    }
}

class NoCoin implements State {
    private final VendingMachine vm;
    NoCoin(VendingMachine vm) { this.vm = vm; }
    public void insertCoin() {
        System.out.println("Coin accepted");
        vm.setState(vm.hasCoin);
    }
    public void pressButton() {
        System.out.println("Insert a coin first");
    }
}

class HasCoin implements State {
    private final VendingMachine vm;
    HasCoin(VendingMachine vm) { this.vm = vm; }
    public void insertCoin() {
        System.out.println("Coin already inserted");
    }
    public void pressButton() {
        vm.release();
        if (vm.getStock() > 0) vm.setState(vm.noCoin);
        else vm.setState(vm.soldOut);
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
        VendingMachine vm = new VendingMachine(2);
        vm.pressButton();
        vm.insertCoin();
        vm.insertCoin();
        vm.pressButton();
        vm.insertCoin();
        vm.pressButton(); // last item -> SoldOut
        vm.insertCoin();
        vm.pressButton();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "State vs Strategy", "content": "Strategy: client picks ONE independent algorithm (`Paypal` vs `CreditCard`); strategies don't know each other. State: object changes behavior across internal states and states explicitly transition (`NoCoin -> HasCoin -> SoldOut`)."},
            {"title": "How Context Eliminates if/else", "content": "Context holds `private State state;` and delegates `insertCoin() { state.insertCoin(); }` — adding a new state only adds a new class."},
            {"title": "Sharing State Objects", "content": "If ConcreteState objects have no instance variables of their own, multiple Contexts can share them like Flyweights!"},
        ],
    },
]
