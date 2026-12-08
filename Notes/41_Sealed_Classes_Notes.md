# Java 17: Sealed Classes and Interfaces (Java #41)

<!-- nav -->
⬅ [40 Java 21: SequencedCollection, SequencedSet and SequencedMap](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40_Sequenced_Collection_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [42 Java 14: Switch Expression and Enhancements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1Vay3BP3eOD--1uECyvE3OGKEAdEvAFQF/view

## 1. The problem first

The biggest problem is the **lack of control in inheritance**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/41_Sealed_Classes_Notes-01.png)

It is not possible to control the hierarchy. **Any class can join it by implementing the interface or extending the class, even if we did not plan for it.**

Example from the hierarchy above: say I **never** planned for a `RotatingCircle` class to be part of this hierarchy, but I cannot prevent someone from extending the parent class and adding it.

Because of this, code that handles every kind of shape always needs a safety net:

```java
void area(Shape shape) {
    if (shape instanceof Circle) {
        // do something
    } else if (shape instanceof Rectangle) {
        // do something
    }
    // ...
    else {
        throw new RuntimeException("unknown shape");
    }
}
```

or

```java
void area(Shape shape) {
    switch (shape.getType()) {
        case CIRCLE:
            // do something
            break;
        case RECTANGLE:
            // do something
            break;
        // ...
        default:
            throw new RuntimeException("unknown shape");
    }
}
```

This **default / else condition becomes important**, so that we can handle an unexpected subclass safely.

So how do we bring control, like **who can extend or implement an interface or class?**

## 2. The solution: sealed classes and interfaces

We can achieve this through **sealed** classes / interfaces in Java.

```java
public sealed interface Shape permits Circle, Rectangle {
}

public final class Circle implements Shape {
}

public non-sealed class Rectangle implements Shape {
}
```

- **`sealed`** + **`permits`**: tells that it can be subclassed, but **only by its own `permits` list**.
- **`final`**: tells that it **cannot be subclassed further.**
- **`non-sealed`**: **removes all restrictions** and can be subclassed freely.

### A few things to consider

- A `permits` type should be a **direct subclass** of the sealed interface or class.
- A `permits` type should be either **`final`, `sealed` or `non-sealed`**.
- **All `permits` types should be present** (future classes or interfaces are not considered), that is, they must exist and be accessible when the sealed type is compiled.

## 3. Let us implement this hierarchy

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/41_Sealed_Classes_Notes-02.png)

```java
public sealed interface Shape permits Circle, Polygon, AbstractShape {
}

public final class Circle implements Shape {
}

public non-sealed interface Polygon extends Shape {
}

public class Hexagon implements Polygon {
}

public sealed abstract class AbstractShape implements Shape permits Rectangle, Triangle {
}

public final class Rectangle extends AbstractShape {
}

public non-sealed class Triangle extends AbstractShape {
}

public class EquilateralTriangle extends Triangle {
}
```

- `Circle` is `final`: **no further subclass allowed.**
- `Polygon` is `non-sealed`: further subclasses are allowed, so `Hexagon` (and any other class) can implement it.
- `AbstractShape` is `sealed` and permits only `Rectangle` and `Triangle`.
- `Rectangle` is `final`: no further subclass allowed.
- `Triangle` is `non-sealed`: `EquilateralTriangle` (and more) can extend it.

What the compiler does if somebody tries to break the rule:

```java
public class Pentagon implements Shape { }
// error: class is not allowed to extend sealed class: Shape
// (as it is not listed in its 'permits' clause)

public class Square extends Rectangle { }
// error: cannot inherit from final Rectangle
```

### Runnable version

Everything in one file (the nested types are `static` so they can sit together):

```java
public class Sealed {

    sealed interface Shape permits Circle, Polygon, AbstractShape { }

    static final class Circle implements Shape { }

    non-sealed interface Polygon extends Shape { }
    static class Hexagon implements Polygon { }

    static sealed abstract class AbstractShape implements Shape permits Rectangle, Triangle { }
    static final class Rectangle extends AbstractShape { }
    static non-sealed class Triangle extends AbstractShape { }
    static class EquilateralTriangle extends Triangle { }

    static String describe(Shape s) {
        return switch (s) {                       // no default needed, the compiler knows every subtype
            case Circle c -> "circle";
            case Polygon p -> "polygon";
            case AbstractShape a -> "abstract shape";
        };
    }

    public static void main(String[] args) {
        System.out.println(describe(new Circle()));
        System.out.println(describe(new Hexagon()));
        System.out.println(describe(new EquilateralTriangle()));
    }
}
```

Output:

```
circle
polygon
abstract shape
```

Because the compiler knows **every permitted subtype** of `Shape`, the `switch` above is checked to be **exhaustive** without a `default` branch. If you add a new permitted type and forget to handle it, the code stops compiling instead of failing at run time. This removes the "unknown subclass" safety net seen in section 1.

**In simple words:** a normal class is an open door, anybody can inherit from it. A **sealed** class is a door with a guest list (`permits`). Each guest on the list must say what happens next: `final` (stop here), `sealed` (another guest list) or `non-sealed` (open the door again).

---

<!-- nav -->
⬅ [40 Java 21: SequencedCollection, SequencedSet and SequencedMap](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40_Sequenced_Collection_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [42 Java 14: Switch Expression and Enhancements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md) ➡
<!-- nav -->
