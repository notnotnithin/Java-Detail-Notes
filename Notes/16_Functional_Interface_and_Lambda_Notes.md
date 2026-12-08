# Functional Interface and Lambda Expression (Java #16)

<!-- nav -->
⬅ [14–15 Interfaces in Java – in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/14_15_Interfaces_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [17 Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17_Java_Reflection_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/10-_r4_MUxosOGzjhw7Snv4NrGhOpoy5s/view?usp=drive_link

What this note covers:
- What is a functional interface
- What is a lambda expression
- How to use a functional interface with a lambda expression
- Advantage of a functional interface
- Types of functional interface: Consumer, Supplier, Function, Predicate
- How to handle the use case when a functional interface extends from another interface (or functional interface)

## 1. What is a functional interface?

- If an interface contains **only 1 abstract method**, that is known as a functional interface.
- Also known as a **SAM** interface (**S**ingle **A**bstract **M**ethod).
- The `@FunctionalInterface` annotation can be used on top of the interface (but it is optional).

```java
@FunctionalInterface
public interface Bird {
    void canFly(String val);
}
// OR, without the annotation (still functional because it has one abstract method)
public interface Bird {
    void canFly(String val);
}
```

The `@FunctionalInterface` annotation **restricts us and throws a compilation error** if we try to add more than 1 abstract method:

```java
@FunctionalInterface
public interface Bird {
    void canFly(String val);
    void getHeight();          // compile error: multiple non-overriding abstract methods
}
```

In a functional interface **only 1 abstract method is allowed**, but we can have other methods like **default methods, static methods, and methods inherited from the `Object` class**:

```java
@FunctionalInterface
public interface Bird {
    void canFly(String val);                 // the one abstract method

    default void getHeight() {
        // default method implementation
    }

    static void canEat() {
        // my static method implementation
    }

    String toString();                       // Object class method (does not count)
}
```

(`toString()`, `equals()` and `hashCode()` are already implemented by the `Object` class, so re-declaring them in the interface does not count as an extra abstract method.)

**In simple words:** a functional interface is an interface with exactly one thing to do. Because it has just one job, you can hand over that job as a small piece of code (a lambda) instead of writing a whole class.

## 2. What is a lambda expression?

A lambda expression is **a way to implement the functional interface.**

### Different ways to implement a functional interface

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/16_Functional_Interface_and_Lambda_Notes-01.png)

**1) Using `implements`**

```java
@FunctionalInterface
public interface Bird {
    void canFly(String val);
}

public class Eagle implements Bird {
    @Override
    public void canFly(String val) {
        System.out.println("Eagle Bird Implementation");
    }
}

Bird eagleObject = new Eagle();
eagleObject.canFly("vertical");
```

**2) Using an anonymous class**

```java
public class Main {
    public static void main(String args[]) {
        Bird eagleObject = new Bird() {
            @Override
            public void canFly(String val) {
                System.out.println("Eagle Bird Implementation");
            }
        };
        eagleObject.canFly("vertical");
    }
}
```

**3) Using a lambda expression**

```java
public class Main {
    public static void main(String args[]) {
        Bird eagleObject = (String value) -> {
            System.out.println("Eagle Bird Implementation");
        };
        eagleObject.canFly("vertical");
    }
}
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/16_Functional_Interface_and_Lambda_Notes-03.png)

- `()` holds the parameters, the **arrow operator `->`** separates them from the body, `{}` is the body.
- Shorter forms of the same lambda:

```java
Bird b1 = (String value) -> System.out.println("flying " + value);   // single statement, no braces
Bird b2 = (value) -> System.out.println("flying " + value);          // parameter type inferred
Bird b3 = value -> System.out.println("flying " + value);            // one parameter: no brackets needed
```

## 3. Advantage of a functional interface

- Much **less code**: no separate class file and no anonymous-class boilerplate.
- The code that does the job sits right where it is used.
- It is the base for the Streams API and for passing behaviour as a parameter (see [28 Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md)).

## 4. Types of functional interface

All of these are present in the package `java.util.function`.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/16_Functional_Interface_and_Lambda_Notes-02.png)

### 4.1 Consumer
Represents an operation that **accepts a single input parameter and returns no result**.

```java
@FunctionalInterface
public interface Consumer<T> {
    void accept(T t);
}
```

```java
public class Main {
    public static void main(String args[]) {
        Consumer<Integer> loggingObject = (Integer val) -> {
            if (val > 10) {
                System.out.println("logging");
            }
        };
        loggingObject.accept(11);       // logging
    }
}
```

### 4.2 Supplier
Represents the **supplier of the result**. Accepts **no input parameter** but produces a result.

```java
@FunctionalInterface
public interface Supplier<T> {
    T get();
}
```

```java
public class Main {
    public static void main(String args[]) {
        Supplier<String> isEvenNumber = () -> "this is the data i am returning";
        System.out.println(isEvenNumber.get());
    }
}
// OR, with a block body
public class Main {
    public static void main(String args[]) {
        Supplier<String> isEvenNumber = () -> {
            return "this is the data i am returning";
        };
        System.out.println(isEvenNumber.get());
    }
}
```

### 4.3 Function
Represents a function that **accepts one argument, processes it and produces a result**.

```java
@FunctionalInterface
public interface Function<T, R> {
    R apply(T t);
}
```

```java
public class Main {
    public static void main(String args[]) {
        Function<Integer, String> integerToString = (Integer num) -> {
            String output = num.toString();
            return output;
        };
        System.out.println(integerToString.apply(64));      // "64"
    }
}
```

### 4.4 Predicate
Represents a function that **accepts one argument and returns a boolean**.

```java
@FunctionalInterface
public interface Predicate<T> {
    boolean test(T t);
}
```

```java
public class Main {
    public static void main(String args[]) {
        Predicate<Integer> isEven = (Integer val) -> {
            if (val % 2 == 0) {
                return true;
            } else {
                return false;
            }
        };
        System.out.println(isEven.test(19));        // false
    }
}
```

| Interface | Method | Input | Output |
|---|---|---|---|
| `Consumer<T>` | `void accept(T t)` | one | none |
| `Supplier<T>` | `T get()` | none | one |
| `Function<T, R>` | `R apply(T t)` | one | one |
| `Predicate<T>` | `boolean test(T t)` | one | boolean |

## 5. When a functional interface extends from another interface

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/16_Functional_Interface_and_Lambda_Notes-04.png)

### Use case 1: functional interface extending a non-functional interface

```java
public interface LivingThing {
    public void canBreathe();                  // abstract
}

@FunctionalInterface
public interface Bird extends LivingThing {   // NOT allowed: Bird now has 2 abstract methods
    void canFly(String val);
}
```

It works if the parent method is a **default** method:

```java
public interface LivingThing {
    default public boolean canBreathe() {      // default, so it does not count
        return true;
    }
}

@FunctionalInterface
public interface Bird extends LivingThing {   // OK: only canFly is abstract
    void canFly(String val);
}
```

### Use case 2: interface extending a functional interface

```java
@FunctionalInterface
public interface LivingThing {
    public boolean canBreathe();
}

public interface Bird extends LivingThing {    // OK: Bird has no @FunctionalInterface, it is a normal interface
    void canFly(String val);                   // so it can have 2 abstract methods
}
```

### Use case 3: functional interface extending another functional interface

```java
@FunctionalInterface
public interface LivingThing {
    public boolean canBreathe();
}

@FunctionalInterface
public interface Bird extends LivingThing {   // NOT allowed if it adds one more abstract method
    void canFly(String val);
}
```

It works if the child only has the same abstract method (re-declared, or nothing new added):

```java
@FunctionalInterface
public interface LivingThing {
    public boolean canBreathe();
}

@FunctionalInterface
public interface Bird extends LivingThing {
    boolean canBreathe();                      // same method re-declared: still one abstract method
}

public class Main {
    public static void main(String args[]) {
        Bird eagle = () -> true;               // lambda for the single abstract method
        System.out.println(eagle.canBreathe());
    }
}
```

A runnable version of the basic pieces:

```java
import java.util.function.*;

public class LambdaDemo {

    @FunctionalInterface
    interface Bird {
        void canFly(String val);
    }

    public static void main(String[] args) {
        Bird eagle = (String value) -> System.out.println("Eagle flies " + value);
        eagle.canFly("vertical");

        Consumer<Integer> logger = val -> { if (val > 10) System.out.println("logging"); };
        logger.accept(11);

        Supplier<String> supplier = () -> "this is the data i am returning";
        System.out.println(supplier.get());

        Function<Integer, String> toStr = num -> num.toString();
        System.out.println(toStr.apply(64));

        Predicate<Integer> isEven = val -> val % 2 == 0;
        System.out.println(isEven.test(19));
    }
}
```

**In simple words:** `Consumer` eats a value, `Supplier` hands one out, `Function` turns one thing into another, and `Predicate` answers yes/no. Java already ships these four so you rarely need to write your own functional interface.

---

<!-- nav -->
⬅ [14–15 Interfaces in Java – in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/14_15_Interfaces_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [17 Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17_Java_Reflection_Notes.md) ➡
<!-- nav -->
