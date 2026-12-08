# Interfaces in Java – in Depth (Java #14, #15)

<!-- nav -->
⬅ [12–13 Enum, POJO, Singleton and Immutable Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [16 Functional Interface and Lambda Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/17tRa9KAj2RrAUbhAT_N8fBOT5BzU_PKb/view?usp=drive_link

What this note covers:
- What is an interface and how to define it
- Why we need an interface
- Methods in an interface
- Fields in an interface
- Interface implementation
- Nested interface
- Difference between interface and abstract class
- **Java 8 interface features:** default method, static method, functional interface and lambda expression (see [16 Functional Interface and Lambda](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md))
- **Java 9 interface features:** private method and private static method

## 1. What is an interface?

An interface is something which helps 2 systems to interact with each other, **without one system having to know the details of the other.** In simple terms, it helps to achieve **ABSTRACTION**.

### How to define an interface

An interface declaration consists of:
- Modifiers
- the `interface` keyword
- Interface name
- Comma separated list of parent interfaces
- Body

Only **public** and **default** (package-private) modifiers are allowed (**protected** and **private** are not allowed for a top-level interface).

```java
public interface Bird {
    public void fly();
}

interface Bird2 {          // default (package-private) modifier
    public void fly();
}
```

A comma separated list of parent interfaces (an interface can extend only from interfaces, not from a class). Example:

```java
public interface NonFlyingBirds extends Bird, LivingThings {
    public void canRun();
}
```

## 2. Why do we need an interface?

### 2.1 Abstraction
Using an interface, we can achieve full abstraction, which means we can define **WHAT** a class must do, but not **HOW** it will do it.

```java
public interface Bird {
    public void fly();
}

public class Eagle implements Bird {
    @Override
    public void fly() {
        // the complex process of flying takes place here
    }
}
```

### 2.2 Polymorphism
- An interface can be used as a **data type**.
- We cannot create the object of an interface, but it can hold the reference of all the classes which implement it. And at runtime, it decides which method needs to be invoked.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/14_15_Interfaces_Notes-01.png)

```java
public interface Bird {
    public void fly();
}

public class Eagle implements Bird {
    @Override
    public void fly() {
        System.out.println("Eagle Fly Implementation");
    }
}

public class Hen implements Bird {
    @Override
    public void fly() {
        System.out.println("Hen Fly Implementation");
    }
}

public class Main {
    public static void main(String args[]) {
        Bird birdObject1 = new Eagle();
        Bird birdObject2 = new Hen();

        birdObject1.fly();      // Eagle Fly Implementation
        birdObject2.fly();      // Hen Fly Implementation
    }
}
```

### 2.3 Multiple inheritance
In Java, multiple inheritance is possible **only through an interface**.

**Diamond problem** with classes:

```java
public class WaterAnimal {
    public boolean canBreathe() { return true; }
}

public class LandAnimal {
    public boolean canBreathe() { return true; }
}

public class Crocodile extends LandAnimal, WaterAnimal {   // compile error: only one class can be extended
}

public class Main {
    public static void main(String args[]) {
        Crocodile obj = new Crocodile();
        obj.canBreathe();       // which canBreathe() should run?
    }
}
```

The same with interfaces works:

```java
public interface LandAnimal {
    public boolean canBreathe();
}

public interface WaterAnimal {
    public boolean canBreathe();
}

public class Crocodile implements LandAnimal, WaterAnimal {
    @Override
    public boolean canBreathe() {
        return true;
    }
}

public class Main {
    public static void main(String args[]) {
        Crocodile obj = new Crocodile();
        obj.canBreathe();
    }
}
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/14_15_Interfaces_Notes-02.png)

**In simple words:** an interface is a contract. It says what a class must be able to do, not how. One interface type can point to many different implementations (polymorphism), and one class can sign many contracts (multiple inheritance), because a contract has no code that could clash.

## 3. Methods in an interface

- All methods are **implicitly public** only.
- A method cannot be declared as `final`.

```java
public interface Bird {
    void fly();                    // same as: public abstract void fly();
    public void hasBeak();
}
```

## 4. Fields in an interface

- Fields are **public, static and final implicitly** (**CONSTANTS**).
- You cannot make a field private or protected.

```java
public interface Bird {
    int MAX_HEIGHT_IN_FEET = 2000;
    // is equal to:
    // public static final int MAX_HEIGHT_IN_FEET = 2000;
}
```

```java
System.out.println(Bird.MAX_HEIGHT_IN_FEET);   // accessed with the interface name
```

## 5. Interface implementation

- An overriding method **cannot have a more restrictive access specifier**.
- A **concrete class must override all the methods** declared in the interface.
- **Abstract classes are not forced** to override all the methods.
- A class can implement from **multiple interfaces**.

```java
public interface Bird {
    public void fly();
}

public class Eagle implements Bird {
    @Override
    public void fly() {
        System.out.println("Eagle Fly Implementation");
    }
}

public class Eagle2 implements Bird {
    @Override
    protected void fly() {      // compile error: attempting to assign weaker access privileges (public -> protected)
        // do something
    }
}
```

**Example of an abstract class implementing an interface:**

```java
public interface Bird {
    public void canFly();
    public void noOfLegs();
}

public abstract class Eagle implements Bird {
    @Override
    public void canFly() {
        // implementation goes here
    }

    public abstract void beakLength();      // the abstract class adds one more abstract method
}

public class WhiteEagle extends Eagle {
    @Override
    public void noOfLegs() {
        // implement interface method
    }

    @Override
    public void beakLength() {
        // implementing abstract class method
    }
}
```

`Eagle` is abstract so it need not implement `noOfLegs()`. The first concrete class below it (`WhiteEagle`) must implement everything that is left.

## 6. Nested interface

- A nested interface can be declared **within another interface**.
- A nested interface can be declared **within a class**.

Generally it is used to group logically related interfaces.

Rules:
- A nested interface declared within an interface **must be public**.
- A nested interface declared within a class **can have any access modifier**.
- When you implement the outer interface, implementation of the inner interface is not required, and vice versa.

```java
public interface Bird {
    public void canFly();

    public interface NonFlyingBird {
        public void canRun();
    }
}

public class Eagle implements Bird {                      // only the outer one
    @Override
    public void canFly() { }
}

public class Eagle2 implements Bird.NonFlyingBird {       // only the inner one
    @Override
    public void canRun() { }
}

public class Eagle3 implements Bird, Bird.NonFlyingBird { // both
    @Override
    public void canRun() { }

    @Override
    public void canFly() { }
}

public class Main {
    public static void main(String args[]) {
        Bird.NonFlyingBird obj = new Eagle2();
        obj.canRun();
    }
}
```

Nested interface inside a class:

```java
public class Bird {
    protected interface NonFlyingBird {
        public void canRun();
    }
}

public class Eagle implements Bird.NonFlyingBird {
    @Override
    public void canRun() { }
}
```

## 7. Interface vs abstract class

| S.No. | Abstract class | Interface |
|---|---|---|
| 1 | Keyword used here is `abstract` | Keyword used here is `interface` |
| 2 | Child classes need to use the keyword `extends` | Child classes need to use the keyword `implements` |
| 3 | It can have both abstract and non-abstract methods | It can have only abstract methods (from Java 8 onwards it can have default, static and private methods too, where we can provide implementation) |
| 4 | It can extend from another class and multiple interfaces | It can only extend from other interfaces |
| 5 | Variables can be static, non-static, final, non-final etc. | Variables are by default CONSTANTS |
| 6 | Variables and methods can be private, protected, public, default | Variables and methods are by default public (in Java 9, a private method is supported) |
| 7 | Multiple inheritance is not supported | Multiple inheritance is supported with this in Java |
| 8 | It can provide the implementation of the interface | It cannot provide implementation of any other interface or abstract class |
| 9 | It can have a constructor | It cannot have a constructor |
| 10 | To declare a method abstract, we have to use the `abstract` keyword and it can be protected, public, default | No need for any keyword to make a method abstract, and by default it is public |

## 8. Java 8 and Java 9 features

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/14_15_Interfaces_Notes-05.png)

### 8.1 Default method (Java 8)

**The problem.** Before Java 8, an interface could have only abstract methods, and all child classes had to provide the implementation. Any new method added to an interface means a change in all its implementations.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/14_15_Interfaces_Notes-03.png)

```java
// Before: Bird has canFly(). Eagle and Sparrow implement it.
// Now we add getMinimumFlyHeight() to Bird, so Eagle and Sparrow must both be changed.
public interface Bird {
    public void canFly();
    public int getMinimumFlyHeight();       // new abstract method breaks every implementation
}
```

**Using a default method:**

```java
public interface Bird {
    public void canFly();                   // abstract

    default int getMinimumFlyHeight() {     // default: has an implementation
        return 100;
    }
}

public class Eagle implements Bird {
    @Override
    public void canFly() {
        // eagle fly implementation
    }
}

public class Sparrow implements Bird {
    @Override
    public void canFly() {
        // sparrow fly logic
    }
}

public class Main {
    public static void main(String args[]) {
        Eagle eagleObj = new Eagle();
        eagleObj.getMinimumFlyHeight();     // 100, no change was needed in Eagle or Sparrow
    }
}
```

**Why was the default method introduced?** To add functionality to an existing legacy interface we need to use a default method. Example: the `stream()` method in the `Collection` interface (a new method added to an old interface, without breaking every collection class).

**Default and multiple inheritance, how to handle.** If two interfaces have the same default method, a class implementing both must override it:

```java
public interface Bird {
    default boolean canBreathe() { return true; }
}

public interface LivingThing {
    default boolean canBreathe() { return true; }
}

public class Eagle implements Bird, LivingThing {
    // compile error: Eagle inherits unrelated defaults for canBreathe() from Bird and LivingThing
}

public class Eagle implements Bird, LivingThing {
    public boolean canBreathe() {            // OK: Eagle overrides it
        return true;
    }
}
```

So `Eagle obj = new Eagle(); obj.canBreathe();` works only with the overriding version.

**How to extend an interface that contains a default method** (LivingThing is the parent interface with `default boolean canBreathe()`, Bird is the child interface):

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/14_15_Interfaces_Notes-04.png)

```java
public interface LivingThing {
    default boolean canBreathe() { return true; }
}

// 1st way: child interface does nothing, Eagle inherits the default
public interface Bird extends LivingThing {
}
public class Eagle implements Bird {
}
// new Eagle().canBreathe() works and returns true

// 2nd way: child interface re-declares it as abstract
public interface Bird2 extends LivingThing {
    boolean canBreathe();                    // now abstract again
}
public class Eagle2 implements Bird2 {
    // without the next method: compile error
    @Override
    public boolean canBreathe() {
        return true;
    }
}

// 3rd way: child interface overrides the default, and can reuse the parent's version
public interface Bird3 extends LivingThing {
    @Override
    default boolean canBreathe() {
        boolean canBreatheOrNot = LivingThing.super.canBreathe();
        // do something else
        return canBreatheOrNot;
    }
}
public class Eagle3 implements Bird3 {
}
```

### 8.2 Static method (Java 8)

- We can provide the implementation of the method in the interface.
- But it **cannot be overridden** by classes which implement the interface.
- We can access it using the **interface name** itself.
- It is public by default.

```java
public interface Bird {
    static boolean canBreathe() {
        return true;
    }
}

public class Eagle implements Bird {
    public void digestiveSystemTestMethod() {
        if (Bird.canBreathe()) {          // called with the interface name
            // do something
        }
    }

    // If you try to define canBreathe() here, it is just treated as a new method of the Eagle class:
    public boolean canBreathe() {
        System.out.println("in interface");
        return true;
    }

    // If you add @Override on it, it will throw a compilation error.
}
```

### 8.3 Private method and private static method (Java 9)

- We can provide the implementation of a method, but with the **private** access modifier, in an interface.
- It brings more readability to the code. For example, if multiple default methods share some code, this can help.
- It can be defined as static and non-static.
- From a static method, we can call only **private static** interface methods.
- A private static method can be called from both static and non-static methods.
- A private interface method cannot be abstract, which means we have to provide the definition.
- It can be used inside the particular interface only.

```java
public interface Bird {
    void canFly();      // this is equivalent to: public abstract void canFly();

    public default void minimumFlyingHeight() {
        myStaticPublicMethod();            // calling static method
        myPrivateMethod();                 // calling private method
        myPrivateStaticMethod();           // calling private static method
    }

    static void myStaticPublicMethod() {
        myPrivateStaticMethod();           // from static we can call other static method only
    }

    private void myPrivateMethod() {
        // private method implementation
    }

    private static void myPrivateStaticMethod() {
        // private static method implementation
    }
}
```

| Caller | Can call |
|---|---|
| static method | only static members (private static method) |
| non-static method | both static and non-static |

A runnable version of all the Java 8 and 9 features together:

```java
interface Bird {
    void canFly();                                   // abstract

    default int getMinimumFlyHeight() {              // Java 8
        return heightHelper();
    }

    static boolean canBreathe() {                    // Java 8
        return true;
    }

    private int heightHelper() {                     // Java 9
        return 100;
    }
}

class Eagle implements Bird {
    public void canFly() { System.out.println("Eagle flies"); }
}

public class InterfaceFeaturesDemo {
    public static void main(String[] args) {
        Eagle e = new Eagle();
        e.canFly();
        System.out.println(e.getMinimumFlyHeight());   // 100
        System.out.println(Bird.canBreathe());         // true
    }
}
```

**In simple words:** default methods let an old interface grow without breaking the classes that already use it. Static methods are utility helpers that live on the interface. Private methods (Java 9) let default methods share code without exposing it.

---

<!-- nav -->
⬅ [12–13 Enum, POJO, Singleton and Immutable Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [16 Functional Interface and Lambda Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md) ➡
<!-- nav -->
