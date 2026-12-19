# data_lab6_patterns.py — PURE DATA, ZERO HTML
# Software Design Patterns — Lab 6: Chain of Responsibility, Command, Mediator (Behavioral Patterns)

LAB6_PATTERNS = [
    {
        "id": "chain_of_responsibility",
        "lab": 6,
        "name": "Chain of Responsibility",
        "category": "Behavioral",
        "icon": "⛓️",
        "color": "cyan",
        "tagline": "Pass a request along a chain of handlers; each handler either handles the request or forwards it to its successor.",
        "when_to_spot": [
            "Approval pipelines or multi-level handlers (TeamLead <= $1,000 -> Manager <= $10,000 -> Director <= $100,000 -> reject/CFO).",
            "A big `if/else if` chain routes a request to different receivers, violating Open/Closed when adding or reordering levels.",
            "Sender does NOT know in advance which handler will fulfill the request — it only calls the head of the chain.",
            "Trigger words: 'chain of handlers', 'successor', 'forward request', 'approval hierarchy', 'context-sensitive help / filters'.",
        ],
        "key_notes": [
            "Each Handler stores ONLY ONE reference: `private Handler successor;` (not references to all candidates).",
            "Template flow in base Handler: `if (canApprove(r)) doApprove(r); else if (successor != null) successor.approve(r); else ...`.",
            "Fluent chaining `a.setSuccessor(b).setSuccessor(c)` lets you build or reorder chains at runtime without touching existing handlers.",
            "Liability: Receipt isn't guaranteed! If no handler handles the request, it can fall off the end of the chain (always handle the `successor == null` fallback).",
        ],
        "blueprint_steps": [
            "1. Create the Request class (e.g., `Purchase` with immutable fields like `item`, `amount`).",
            "2. Create abstract `Handler` (`Approver`) holding `private Approver successor;`, a `setSuccessor(next)` method, and a `final` template `handle(request)` method.",
            "3. Create Concrete Handlers (`TeamLead`, `Manager`, `Director`) implementing `canApprove(r)` and `doApprove(r)`.",
            "4. Client wires the chain at runtime (`a.setSuccessor(b).setSuccessor(c)`) and sends requests ONLY to the head of the chain.",
        ],
        "skeleton_code": """abstract class Handler {
    private Handler successor;

    public Handler setSuccessor(Handler next) {
        this.successor = next;
        return next;
    }

    public final void handle(int value) {
        if (canHandle(value)) {
            process(value);
        } else if (successor != null) {
            successor.handle(value);
        } else {
            System.out.println("Unhandled request: " + value);
        }
    }

    protected abstract boolean canHandle(int value);
    protected abstract void process(int value);
}""",
        "slide_examples": [
            {
                "title": "Lab 6 Slides 19–24 Hands-On 1: Purchase Approval Chain",
                "problem": "Approve purchases based on amount: TeamLead (<= $1,000), Manager (<= $10,000), Director (<= $100,000). Bigger amounts print 'Nobody can approve'. Must allow adding CFO later without editing existing handlers.",
                "code": """class Purchase {
    private final String item;
    private final double amount;

    Purchase(String item, double amount) {
        this.item = item;
        this.amount = amount;
    }

    double getAmount() { return amount; }

    @Override
    public String toString() {
        return String.format("%s ($%,.0f)", item, amount);
    }
}

abstract class Approver {
    private Approver successor;

    Approver setSuccessor(Approver next) {
        this.successor = next;
        return next; // enables fluent chaining
    }

    public final void approve(Purchase r) {
        if (canApprove(r)) {
            doApprove(r);
        } else if (successor != null) {
            successor.approve(r);
        } else {
            System.out.println("Nobody can approve " + r);
        }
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
        Approver a = new TeamLead();
        a.setSuccessor(new Manager())
         .setSuccessor(new Director());

        a.approve(new Purchase("Mouse", 250));
        a.approve(new Purchase("Laptop", 4500));
        a.approve(new Purchase("Server", 60000));
        a.approve(new Purchase("Datacenter", 2_000_000));
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Chain of Responsibility Core Idea", "content": "Decouple sender from receiver by chaining handlers via `successor` and letting each handler either handle the request or forward it."},
            {"title": "Main Liability of Chain of Responsibility", "content": "Receipt isn't guaranteed: a request can fall off the end of the chain if no handler matches or the chain isn't configured properly."},
            {"title": "Fluent Chaining Trick", "content": "`setSuccessor(next)` returns `next` so the client can write `a.setSuccessor(b).setSuccessor(c)` cleanly."},
        ],
    },
    {
        "id": "command",
        "lab": 6,
        "name": "Command Pattern",
        "category": "Behavioral",
        "icon": "🎛️",
        "color": "violet",
        "tagline": "Encapsulate a request as a first-class Command object so you can parameterize invokers, queue/log requests, and support Undo/Redo.",
        "when_to_spot": [
            "An invoker (remote buttons, menu items, editor) triggers actions without knowing anything about the underlying Receiver (`Light`, `Fan`, `Document`).",
            "Need UNDO / REDO stacks (`undoStack`, `redoStack`), action queues, logs, or macros.",
            "Replacing `if (button.equals(\"PASTE\")) doc.paste(); else if ...` with polymorphic `Command` objects having `execute()` and `undo()`.",
            "Trigger words: 'encapsulate request as object', 'execute() & undo()', 'Invoker / Receiver', 'RemoteControl', 'undo/redo stack'.",
        ],
        "key_notes": [
            "5 Roles: Command (`interface Command { void execute(); void undo(); }`), ConcreteCommand (`LightOn`, `InsertCmd`), Receiver (`Light`, `Document`), Invoker (`RemoteControl`, `Editor`), Client (`Main`).",
            "Also known as Action or Transaction (GoF p. 233).",
            "Undo needs state: `FanSpeed` saves `previous` speed in `execute()`; `DeleteCmd` saves the `deleted` substring in `execute()` so `undo()` can re-insert it.",
            "In multi-level Undo/Redo (`Editor`), running a new command pushes onto `undoStack` AND clears `redoStack`!",
        ],
        "blueprint_steps": [
            "1. Define `interface Command { void execute(); void undo(); }`.",
            "2. Create Receiver class(es) (`Light`, `Fan`, `Document`) containing the real business/device operations.",
            "3. Create ConcreteCommand classes holding a Receiver reference + any parameters/previous state needed for `undo()`.",
            "4. Create Invoker (`RemoteControl` or `Editor`) holding Command slots or `undoStack`/`redoStack`, calling only `c.execute()` / `c.undo()`.",
            "5. Client creates Receivers and ConcreteCommands, wires them into the Invoker, and triggers them.",
        ],
        "skeleton_code": """interface Command {
    void execute();
    void undo();
}

class Receiver {
    public void action() { System.out.println("Action executed"); }
    public void reverse() { System.out.println("Action undone"); }
}

class ConcreteCommand implements Command {
    private final Receiver receiver;
    public ConcreteCommand(Receiver r) { this.receiver = r; }
    public void execute() { receiver.action(); }
    public void undo() { receiver.reverse(); }
}

class Invoker {
    private Command last;
    public void run(Command c) { c.execute(); last = c; }
    public void undoLast() { if (last != null) last.undo(); }
}""",
        "slide_examples": [
            {
                "title": "Lab 6 Slides 36–41 Hands-On 1: Smart-Home Remote Control",
                "problem": "A 3-slot programmable `RemoteControl` controls `Light` and `Fan` without knowing their classes, supporting `press(slot)` and `undo()`.",
                "code": """interface Command {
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
    void setSpeed(int s) {
        speed = s;
        System.out.println("Fan speed " + s);
    }
}

class LightOn implements Command {
    private final Light light;
    LightOn(Light l) { light = l; }
    public void execute() { light.on(); }
    public void undo()    { light.off(); }
}

class LightOff implements Command {
    private final Light light;
    LightOff(Light l) { light = l; }
    public void execute() { light.off(); }
    public void undo()    { light.on(); }
}

class FanSpeed implements Command {
    private final Fan fan;
    private final int speed;
    private int previous; // state saved for undo

    FanSpeed(Fan f, int s) { fan = f; speed = s; }
    public void execute() {
        previous = fan.getSpeed();
        fan.setSpeed(speed);
    }
    public void undo() { fan.setSpeed(previous); }
}

class RemoteControl {
    private final Command[] slots = new Command[3];
    private Command last;

    void setCommand(int slot, Command c) { slots[slot] = c; }
    void press(int slot) {
        slots[slot].execute();
        last = slots[slot];
    }
    void undo() {
        if (last == null) return;
        last.undo();
        last = null;
    }
}

public class Main {
    public static void main(String[] args) {
        Light light = new Light();
        Fan fan = new Fan();
        RemoteControl rc = new RemoteControl();
        rc.setCommand(0, new LightOn(light));
        rc.setCommand(1, new LightOff(light));
        rc.setCommand(2, new FanSpeed(fan, 3));

        rc.press(0);
        rc.press(2);
        rc.undo(); // fan back to 0
        rc.press(1);
        rc.undo(); // light back ON
    }
}""",
            },
            {
                "title": "Lab 6 Slides 42–48 Hands-On 2: Text Editor Unlimited Undo / Redo",
                "problem": "Support `InsertCmd` and `DeleteCmd` on a `Document` with unlimited `undo()` and `redo()` stacks. Running a new command clears the redo stack.",
                "code": """import java.util.*;

interface Command {
    void execute();
    void undo();
}

class Document {
    private final StringBuilder text = new StringBuilder();
    void insert(int pos, String s) { text.insert(pos, s); }
    String delete(int pos, int len) {
        int end = pos + len;
        String gone = text.substring(pos, end);
        text.delete(pos, end);
        return gone;
    }
    public String toString() { return "\\"" + text + "\\""; }
}

class InsertCmd implements Command {
    private final Document doc;
    private final int pos;
    private final String text;
    InsertCmd(Document d, int pos, String text) {
        this.doc = d; this.pos = pos; this.text = text;
    }
    public void execute() { doc.insert(pos, text); }
    public void undo()    { doc.delete(pos, text.length()); }
}

class DeleteCmd implements Command {
    private final Document doc;
    private final int pos, len;
    private String deleted; // remembered state
    DeleteCmd(Document d, int pos, int len) {
        this.doc = d; this.pos = pos; this.len = len;
    }
    public void execute() { deleted = doc.delete(pos, len); }
    public void undo()    { doc.insert(pos, deleted); }
}

class Editor {
    private final Deque<Command> undoStack = new ArrayDeque<>();
    private final Deque<Command> redoStack = new ArrayDeque<>();
    private final Document doc;

    Editor(Document doc) { this.doc = doc; }

    void run(Command c) {
        c.execute();
        undoStack.push(c);
        redoStack.clear();
        System.out.println("do   -> " + doc);
    }

    void undo() {
        if (undoStack.isEmpty()) return;
        Command c = undoStack.pop();
        c.undo();
        redoStack.push(c);
        System.out.println("undo -> " + doc);
    }

    void redo() {
        if (redoStack.isEmpty()) return;
        Command c = redoStack.pop();
        c.execute();
        undoStack.push(c);
        System.out.println("redo -> " + doc);
    }
}

public class Main {
    public static void main(String[] args) {
        Document doc = new Document();
        Editor ed = new Editor(doc);
        ed.run(new InsertCmd(doc, 0, "Hello"));
        ed.run(new InsertCmd(doc, 5, " World"));
        ed.run(new DeleteCmd(doc, 0, 6));
        ed.undo();
        ed.undo();
        ed.redo();
        ed.run(new InsertCmd(doc, 11, "!"));
        ed.redo(); // nothing: redo was cleared
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Command 5 Roles", "content": "Command interface, ConcreteCommand, Receiver (does real work), Invoker (calls execute/undo), Client (wires commands to receivers)."},
            {"title": "Command Undo Rule", "content": "Any destructive command (like `FanSpeed` or `DeleteCmd`) must save the previous/deleted state inside `execute()` so `undo()` can reverse it."},
            {"title": "Undo/Redo Stack Invariant", "content": "When a new command runs, push it to `undoStack` and `redoStack.clear()`. On `undo()`, pop from `undoStack` -> `c.undo()` -> push to `redoStack`."},
        ],
    },
    {
        "id": "mediator",
        "lab": 6,
        "name": "Mediator Pattern",
        "category": "Behavioral",
        "icon": "🕸️",
        "color": "emerald",
        "tagline": "Centralize complex many-to-many communication between peer objects inside a single Mediator so colleagues never reference each other directly.",
        "when_to_spot": [
            "UI Dialog forms (CheckBox, TextBox, Button, ListBox), chat rooms, or air traffic control where many peers depend on each other.",
            "Without Mediator, each widget holds references to all its peers (many-to-many spaghetti coupling) and cannot be reused alone.",
            "Colleagues only know the Mediator interface (`dialog.widgetChanged(this)`) — they NEVER call each other directly.",
            "Trigger words: 'centralize interaction', 'many-to-many -> one-to-many', 'Colleague', 'DialogMediator', 'chat room / air traffic'.",
        ],
        "key_notes": [
            "4 Roles: Mediator interface (`DialogMediator`), ConcreteMediator (`LoginDialog`), Colleague base (`Widget`), ConcreteColleagues (`CheckBox`, `TextBox`, `Button`).",
            "Also known as Controller or Intermediary (GoF p. 273).",
            "Turns many-to-many peer connections into a clean one-to-many star centered on the Mediator.",
            "Liability: Mediator centralizes control and can grow into a complex monolith if too many rules pile into it.",
        ],
        "blueprint_steps": [
            "1. Create `Mediator` interface with notification method(s) (e.g., `void widgetChanged(Widget w)`).",
            "2. Create abstract `Colleague` (`Widget`) holding `protected final DialogMediator dialog;` and a helper `changed()` calling `dialog.widgetChanged(this)`.",
            "3. Create Concrete Colleagues (`CheckBox`, `TextBox`, `Button`) that call `changed()` whenever their state updates — zero references to peer widgets!",
            "4. Create `ConcreteMediator` (`LoginDialog`) owning all widgets and implementing all coordination rules inside `widgetChanged(Widget w)`.",
        ],
        "skeleton_code": """interface Mediator {
    void notify(Colleague sender);
}

abstract class Colleague {
    protected final Mediator mediator;
    public Colleague(Mediator m) { this.mediator = m; }
    protected void changed() { mediator.notify(this); }
}

class ConcreteMediator implements Mediator {
    // holds all colleagues and implements interaction rules
    public void notify(Colleague sender) {
        // inspect colleagues and update peers
    }
}""",
        "slide_examples": [
            {
                "title": "Lab 6 Slides 61–66 Hands-On 3: Login / Register Dialog",
                "problem": "Widgets (`newUser` CheckBox, `user`/`pass`/`confirm` TextBoxes, `button` Button) depend on each other without knowing one another. Checking 'new user' shows Confirm and switches button label to 'Register'; button enables only when inputs are valid.",
                "code": """interface DialogMediator {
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
    void setChecked(boolean c) {
        checked = c;
        changed();
    }
}

class TextBox extends Widget {
    String text = "";
    boolean visible = true;
    TextBox(DialogMediator d) { super(d); }
    void setText(String t) {
        text = t;
        changed();
    }
}

class Button extends Widget {
    String label = "Login";
    boolean enabled = false;
    Button(DialogMediator d) { super(d); }
    void click() {
        System.out.println(enabled ? "-> " + label + " pressed" : "-> (button disabled)");
    }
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
        render();
    }

    private void render() {
        String s = button.enabled ? "ON" : "off";
        String c = confirm.visible ? " +confirm" : "";
        System.out.println("[" + button.label + "] " + s + c);
    }
}

public class Main {
    public static void main(String[] args) {
        LoginDialog d = new LoginDialog();
        d.user.setText("alice");
        d.pass.setText("s3cret");
        d.button.click();
        d.newUser.setChecked(true);
        d.confirm.setText("oops");
        d.confirm.setText("s3cret");
        d.button.click();
    }
}""",
            },
        ],
        "flashcards": [
            {"title": "Mediator Core Benefit", "content": "Replaces tangled many-to-many connections between peer objects with one-to-many communication through a single Mediator."},
            {"title": "Mediator vs Observer", "content": "Observer broadcasts 1-to-many updates from a Subject to independent Observers. Mediator coordinates 2-way interactive rules among peer Colleagues so peers never reference each other."},
            {"title": "Main Liability of Mediator", "content": "Because all coordination logic moves into one place, the ConcreteMediator can become a complex monolith."},
        ],
    },
]
