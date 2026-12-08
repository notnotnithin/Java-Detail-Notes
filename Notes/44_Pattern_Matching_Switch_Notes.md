# Java 21: Pattern Matching for Switch (Java #44)

<!-- nav -->
⬅ [43 Java 16: Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [45 Java 16: Records](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/45_Records_Notes.md) ➡
<!-- nav -->

Source: https://1drv.ms/o/c/6b364628c29feb52/IgBJQS9wVkkaRI78ISwP-lLlAfGEeBDYaF6j_APJuTQmUmQ

We have already covered the switch statement in [21 Control Flow Statements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md) and the Java 14 changes in [42 Switch Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md).

## 1. Supported data types

The classic switch supports:

- 4 primitive types: `int`, `short`, `byte`, `char`
- Wrapper types of the above primitives: `Integer`, `Short`, `Byte`, `Character`
- Enum
- String

```java
int a = 2;
switch (a) {
    case 1:
        System.out.println("Monday");
        break;
    case 2:
        System.out.println("Tuesday");
        break;
    default:
        System.out.println("rest of the week");
}

// or
int a = 2;
System.out.println(
    switch (a) {
        case 1 -> "Monday";
        case 2 -> "Tuesday";
        default -> "Rest of the week";
    });
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/44_Pattern_Matching_Switch_Notes-01.png)

Java 21 pattern matching for switch has two sides:

1. It supports all that the classic switch can. **No change in that.**
2. **Pattern matching for objects**, i.e. classes, interfaces, abstract types, wrapper objects.

## 2. Example

```java
Object obj = "hello world";

switch (obj) {
    case String s:
        System.out.println("String: " + s);    // s is automatically cast
        break;
    case Integer i:
        System.out.println("Integer: " + i);
        break;
    default:
        System.out.println("Other type");
}
```

Internally it might be doing something similar to what pattern matching of `instanceof` does ([43 Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md)):

```java
if (obj instanceof String s) {
    System.out.println("String: " + s);
}
else if (obj instanceof Integer i) {
    System.out.println("Integer: " + i);
}
else {
    System.out.println("Other type");
}
```

That is one of the reasons why pattern matching on switch is **slower** than the classic switch (which uses a jump table / lookup table instead of if-else).

## 3. Scope of the pattern variable is within the block only

It **cannot be accessed** in:

- other case blocks
- the default block
- after the switch

```java
switch (obj) {
    case String s:
        System.out.println("String: " + s);   // s is automatically cast
        // s is only visible within this case
        break;
    default:
        // s is not visible here
        System.out.println("Other type");
}
// s is not visible here
```

## 4. Classes and inheritance

```java
public interface Vehicle { public void drive(); }
public class TwoWheeler implements Vehicle { /* drive */ }
public class FourWheeler implements Vehicle { /* drive */ }
public class Bike extends TwoWheeler { }
public class Cycle extends TwoWheeler { }
```

Here the order of cases matters. A **general (parent) type placed before its children** makes the later cases unreachable, and a pattern that can never match is a compile error.

```java
public void validate(TwoWheeler twObj) {

    switch (twObj) {
        case Bike bikeObj:
            // Valid: TwoWheeler twObj = new Bike();
            bikeObj.drive();
            break;
        case Cycle cycleObj:
            // Valid: TwoWheeler twObj = new Cycle();
            cycleObj.drive();
            break;
        case FourWheeler fwObj:
            // Invalid: TwoWheeler twObj = new FourWheeler();   (required type TwoWheeler, provided FourWheeler)
            fwObj.drive();
            break;
        case Vehicle vh:
            // Valid: parent type, which can handle TwoWheeler and all its child classes.
            // All possible use-cases can be caught here,
            // but it is a duplicate of the below case, that is why we see the error
            // "Duplicate unconditional pattern"
            System.out.println("all other types of vehicles");
            break;
        case TwoWheeler tw:
            // Possible: this class can handle TwoWheeler and all its child classes.
            // All possible use-cases can be caught here,
            // but it is a duplicate of the above case, that is why we see the error
            System.out.println("all other types of two vehicles");
            break;
    }
}
```

The correct version keeps only the cases that make sense:

```java
public void validate(TwoWheeler twObj) {
    switch (twObj) {
        case Bike bikeObj:
            bikeObj.drive();
            break;
        case Cycle cycleObj:
            cycleObj.drive();
            break;
        case TwoWheeler tw:
            // this case can handle TwoWheeler and all its child classes
            System.out.println("all other types of two wheelers");
            break;
    }
}
```

## 5. Pattern matching with enum

Without pattern matching:

```java
enum Color {RED, GREEN, BLUE, YELLOW}

Object obj = Color.RED;

switch (obj) {
    case Color.RED:
        System.out.println("Red");
        break;
    case Color.GREEN:
        System.out.println("Green");
        break;
    default:
        System.out.println("Other");
}
```

With pattern matching:

```java
Object obj = Color.RED;

switch (obj) {
    case Color c:
        System.out.println(c.name());
        break;
    default:
        System.out.println("Other");
}
```

## 6. Null handling

The usual claim is that a pattern matching switch is null safe and that `default` handles null automatically:

```java
Object obj = null;

switch (obj) {
    case String s:
        System.out.println("String: " + s);
        break;
    default:
        System.out.println("Null or other type");
}
```

**Careful:** in Java 21 a `switch` over an object still throws `NullPointerException` for a `null` selector **unless there is an explicit `case null`**. `default` alone does not catch null (the runnable demo below shows it). To handle null, write:

```java
switch (obj) {
    case null -> System.out.println("null handled here");
    case String s -> System.out.println(s);
    default -> System.out.println("other");
}
```

## 7. Grouping pattern

It is not possible to group multiple patterns that declare pattern variables:

```java
Shape obj = new Circle();

switch (obj) {
    case Circle c:
    case Square s:       // error: multiple switch labels are permitted for a switch labeled statement group
                         // only if none of them declare any pattern variables
        System.out.println("shape circle or Square");
        break;
    default:
        System.out.println("other");
}
```

Write one `case` for each pattern (`case Circle c -> ...; case Square s -> ...`).

## 8. Guarded pattern

It helps to add an additional condition on pattern matching using **`when`**.

```java
// instead of this
switch (obj) {
    case String s:
        if (s.contains("h") || s.contains("H")) {
            // do something
        }
        break;
    default:
        System.out.println("all other cases");
};

// write this
Object obj = "HelloWorld";
switch (obj) {
    case String s when (s.contains("h") || s.contains("H")):
        System.out.println(s);
        break;
    default:
        System.out.println("all other cases");
};
```

## 9. Runnable demo (Java 21 or later)

```java
public class PmSwitch {
    interface Vehicle { void drive(); }
    static class TwoWheeler implements Vehicle { public void drive() { System.out.println("two"); } }
    static class Bike extends TwoWheeler { }
    static class Cycle extends TwoWheeler { }
    static class FourWheeler implements Vehicle { public void drive() { System.out.println("four"); } }
    enum Color { RED, GREEN, BLUE, YELLOW }
    sealed interface Shape permits Circle, Square { }
    record Circle() implements Shape { }
    record Square() implements Shape { }

    static void describe(Object obj) {
        switch (obj) {
            case String s -> System.out.println("String: " + s);
            case Integer i -> System.out.println("Integer: " + i);
            default -> System.out.println("Other type");
        }
    }

    static void validate(TwoWheeler twObj) {
        switch (twObj) {
            case Bike bikeObj -> System.out.println("bike");
            case Cycle cycleObj -> System.out.println("cycle");
            case TwoWheeler tw -> System.out.println("all other types of two wheelers");   // general type goes last
        }
    }

    public static void main(String[] args) {
        describe("hello world"); describe(5); describe(2.5);

        validate(new Bike()); validate(new TwoWheeler());

        Object c = Color.RED;
        switch (c) {
            case Color col -> System.out.println(col.name());
            default -> System.out.println("Other");
        }

        Object n = null;
        try {
            switch (n) {
                case String s -> System.out.println("String: " + s);
                default -> System.out.println("Null or other type");
            }
        } catch (NullPointerException e) {
            System.out.println("NPE: a switch without 'case null' still throws on null");
        }
        switch (n) {
            case null -> System.out.println("handled with case null");
            case String s -> System.out.println(s);
            default -> System.out.println("other");
        }

        Shape sh = new Circle();
        switch (sh) {
            case Circle ci -> System.out.println("circle");
            case Square sq -> System.out.println("square");
        }

        Object o = "HelloWorld";
        switch (o) {
            case String s when (s.contains("h") || s.contains("H")) -> System.out.println(s);
            default -> System.out.println("all other cases");
        }
    }
}
```

Output:

```
String: hello world
Integer: 5
Other type
bike
all other types of two wheelers
RED
NPE: a switch without 'case null' still throws on null
handled with case null
circle
HelloWorld
```

**In simple words:** the new switch can look at the **type** of an object and give you the casted variable in one go (`case String s`), add a condition with `when`, and (with a sealed type, see [41 Sealed Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md)) the compiler can check you covered every subtype. Put the specific types first and the general type last, and add `case null` if null is possible.

---

<!-- nav -->
⬅ [43 Java 16: Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [45 Java 16: Records](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/45_Records_Notes.md) ➡
<!-- nav -->
