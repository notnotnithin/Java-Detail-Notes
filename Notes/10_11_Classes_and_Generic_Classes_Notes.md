# Classes and Generic Classes in Java (Java #10, #11)

<!-- nav -->
⬅ [09 Java Memory Management and Garbage Collector](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/09_Memory_Management_and_Garbage_Collector_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [12–13 Enum, POJO, Singleton and Immutable Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1eE5Pculcp0qem6tMPHDz9h-jhMclzGIt/view?usp=drive_link

# Part A – Classes in Java

## 1. Types of classes

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-01.png)

- Concrete class
- Abstract class
- Super class and sub class
- Object class
- Nested class
  - Inner class (non-static nested class)
    - Anonymous inner class
    - Member inner class
    - Local inner class
  - Static nested class / static class
- Generic class
- POJO class
- Enum class
- Final class
- Singleton class
- Immutable class
- Wrapper class

(Enum, POJO, Singleton and Immutable are covered in [12–13 Enum, POJO, Singleton and Immutable](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md), wrapper classes in [06 Reference Data Types](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md).)

## 2. Concrete class

- These are the classes that we can **create an instance of using the `new` keyword**.
- **All the methods** in this class have an implementation.
- It can also be a child class of an interface or extend an abstract class.
- A class access modifier can be `public` or `package private` (no explicit modifier defined).

```java
public class Person {
    int empID;

    Person(int empID) {
        this.empID = empID;
    }

    public int getEmpID() {
        return empID;
    }
}

public interface Shape {
    public void computeArea();
}

public class Rectangle implements Shape {
    @Override
    public void computeArea() {
        System.out.println("Compute Rectangle Area");
    }
}
```

## 3. Abstract class (0 to 100% abstraction)

- Shows only important features to users and hides the internal implementation.
- The class is declared as abstract with the keyword `abstract`.
- It can have **both abstract methods (method without a body) and non-abstract methods**.
- **We cannot create an instance of this class.**
- If a parent has some features which all child classes have in common, then this can be used.
- **Constructors can be created inside them**, and with the `super` keyword from child classes we can access them.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-02.png)

```java
public abstract class Car {
    int mileage;

    Car(int mileage) {
        this.mileage = mileage;
    }

    public abstract void pressBreak();      // abstract method
    public abstract void pressClutch();     // abstract method

    public int getNumberOfWheels() {        // non-abstract method
        return 4;
    }
}

// another abstract class inheriting the above abstract class
public abstract class LuxuryCar extends Car {
    LuxuryCar(int mileage) {
        super(mileage);
    }

    public abstract void pressDualBreakSystem();    // additional abstract method

    @Override
    public void pressBreak() {
        // implementation of it goes here
    }
}

// concrete class inheriting the abstract class (LuxuryCar)
public class Audi extends LuxuryCar {
    Audi(int mileage) {
        super(mileage);
    }

    @Override
    public void pressClutch() {
        // its implementation goes here
    }

    @Override
    public void pressDualBreakSystem() {
        // its implementation goes here
    }
}
```

Both remaining abstract methods (`pressClutch` and `pressDualBreakSystem`) are implemented in `Audi`, so `Audi` is concrete and can be instantiated.

**In simple words:** an abstract class is a half-finished class. It can hold ready-made code (like `getNumberOfWheels`) and promises (abstract methods) that a child must complete. You cannot build it directly, only through a complete child.

## 4. Super class and sub class

- A class that is derived from another class is called a **subclass**.
- The class through which the subclass is derived is called the **superclass**.
- In Java, in the absence of any explicit superclass, **every class is implicitly a subclass of the `Object` class**.
- `Object` is the topmost class in Java. It has some common methods like `clone()`, `toString()`, `equals()`, `notify()`, `wait()` etc.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-03.png)

```java
public class Person {
    int empID;
    Person(int empID) { this.empID = empID; }
}

public abstract class Car { }
public class Audi extends Car { }
```

```java
public class ObjectTest {
    static class Person { Person(int empID) { } }
    static class Audi { Audi(int mileage) { } }

    public static void main(String[] args) {
        Object obj1 = new Person(1);
        Object obj2 = new Audi(10);

        System.out.println(obj1.getClass());
        System.out.println(obj2.getClass());
    }
}
// output:
// class ObjectTest$Person
// class ObjectTest$Audi
```

Since `Object` is the parent class of every class in Java, and we know that the reference of a child class can be kept in a parent-class variable, `Audi` and `Person` objects can be kept in a reference of `Object`.

## 5. Nested class

A class within another class is called a **nested class**.

**When to use?**
- If you know that a class A will be used by only one other class B, then instead of creating a new file (`A.java`) for it, we can create a nested class inside class B itself.
- It also helps us **group logically related classes in one file**.

**Scope:** its scope is the same as that of its outer class.

It is of 2 types:
- **Static nested class**
- **Non-static nested class** (inner class)
  - Member inner class
  - Local inner class
  - Anonymous inner class

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-04.png)

### 5.1 Static nested class

- It does **not** have access to the non-static instance variables and methods of the outer class.
- Its object can be created **without creating the object of the outer class**.
- It can be `private`, `public`, `protected` or package-private (default, no explicit declaration).

```java
class OuterClass {
    int instanceVariable = 10;
    static int classVariable = 20;

    static class NestedClass {
        public void print() {
            System.out.println(classVariable + instanceVariable);   // ERROR
            // a static nested class can only access static variables / methods
        }
    }
}
```

Corrected, using only the static variable:

```java
class OuterClass {
    int instanceVariable = 10;
    static int classVariable = 20;

    static class NestedClass {
        public void print() {
            System.out.println(classVariable);     // 20
        }
    }
}

public class ObjectTest {
    public static void main(String args[]) {
        OuterClass.NestedClass nestedObj = new OuterClass.NestedClass();
        nestedObj.print();
    }
}
```

Since static classes can be accessed directly with the name of the class, we need the name of the outer class. Hence an object of the outer class was not needed.

**Nested classes can be created with any type of access modifier**, i.e. public, private, protected, default (package-protected).

Example of a nested class with `private` access modifier. A nested class object can be created within the same class itself:

```java
class OuterClass {
    int instanceVariable = 10;
    static int classVariable = 20;

    private static class NestedClass {
        public void print() {
            System.out.println(classVariable);
        }
    }

    public void display() {
        NestedClass nestedObj = new NestedClass();
        nestedObj.print();
    }
}

public class ObjectTest {
    public static void main(String args[]) {
        OuterClass outerClassObj = new OuterClass();
        outerClassObj.display();
    }
}
```

So to access the private nested class, we had to create an object within the class itself and then expose it through a public method.

### 5.2 Member inner class (non-static nested class)

- It has access to **all the instance variables and methods of the outer class**.
- Its object can be created only **after creating the object of the outer class**.
- It can be private, public, protected, default.

```java
class OuterClass {
    int instanceVariable = 10;
    static int classVariable = 20;

    class InnerClass {
        public void print() {
            System.out.println(classVariable + instanceVariable);   // 30
        }
    }
}

public class ObjectTest {
    public static void main(String args[]) {
        OuterClass outerClassObj = new OuterClass();
        OuterClass.InnerClass innerClassObj = outerClassObj.new InnerClass();   // needs the outer object
        innerClassObj.print();
    }
}
```

### 5.3 Local inner class

- These are classes which are defined in any block like a for loop, while loop block, if condition block, method etc.
- It **cannot be declared as private, protected or public**. Only the default (not explicitly defined) access modifier is used.
- It **cannot be instantiated outside of this block**.

```java
class OuterClass {
    int instanceVariable = 1;
    static int classVariable = 2;

    public void display() {
        int methodLocalVariable = 3;

        class LocalInnerClass {
            int localInnerVariable = 4;

            public void print() {
                System.out.println(instanceVariable + classVariable + methodLocalVariable + localInnerVariable);   // 10
            }
        }

        LocalInnerClass localObj = new LocalInnerClass();
        localObj.print();
    }
}
```

So it can be invoked inside the block only. As soon as the scope of the block ends, its scope also ends.

### 5.4 Inheritance in nested classes

**Example 1: one inner class can inherit another inner class in the same outer class.**

```java
class OuterClass {
    int instanceVariable = 1;
    static int classVariable = 2;

    class InnerClass1 {
        int innerClass1 = 3;
    }

    class InnerClass2 extends InnerClass1 {
        int innerClass2 = 4;

        void display() {
            System.out.println(innerClass1 + innerClass2 + instanceVariable + classVariable);   // 10
        }
    }
}

public class ObjectTest {
    public static void main(String args[]) {
        OuterClass outerClassObj = new OuterClass();
        OuterClass.InnerClass2 innerClass2Obj = outerClassObj.new InnerClass2();
        innerClass2Obj.display();
    }
}
```

**Example 2: a static nested class inherited by a different class.**

```java
class OuterClass {
    static class NestedClass {                  // static nested class
        public void display() {
            System.out.println("inside NestedClass");
        }
    }
}

public class SomeOtherClass extends OuterClass.NestedClass {
    public void display1() {
        display();
    }
}
```

**Example 3: a non-static inner class inherited by a different class.**

```java
class OuterClass {
    class InnerClass {
        public void display() {
            System.out.println("inside InnerClass");
        }
    }
}

public class SomeOtherClass extends OuterClass.InnerClass {

    SomeOtherClass() {
        new OuterClass().super();
        // as you know, when a child class constructor is invoked, it first invokes the constructor of the parent.
        // but here the parent is an inner class, so it can only be accessed by the object of the outer class only.
    }

    public void display1() {
        display();
    }
}
```

### 5.5 Anonymous inner class

An inner class **without a name** is called an anonymous class.

**Why is it used?** When we want to **override the behaviour of a method without even creating any subclass**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-05.png)

```java
public abstract class Car {
    public abstract void pressBreak();
}

public class Test {
    public static void main(String args[]) {
        Car audiCarObj = new Car() {
            @Override
            public void pressBreak() {
                // my audi specific implementation here
                System.out.println("Audi specific break changes");
            }
        };

        audiCarObj.pressBreak();
    }
}
```

Now we know that we cannot create an object of an abstract class, but here we did. Two things happened behind the scene:
1. A **sub class is created**, and its name is decided by the compiler (for example `Test$1`).
2. It **creates an object of the sub class** and assigns its reference to the variable.

The decompiled class file looks like this:

```java
final class Test$1 extends Car {
    Test$1() {
    }

    public void pressBreak() {
        System.out.println("Audi specific break changes");
    }
}
```

Similarly for an interface, it works in the same way:

```java
Shape circle = new Shape() {
    @Override
    public void computeArea() {
        System.out.println("Circle area");
    }
};
circle.computeArea();
```

**In simple words:** a static nested class is a normal class that just lives inside another class's file and cannot touch the outer object's instance fields. An inner class is tied to one outer object and can use everything in it. A local class lives only inside one method. An anonymous class is a one-off child class made on the spot, without a name.

# Part B – Generic Classes

## 6. Why generics?

A generic class helps us write a class in a generic manner that **helps to avoid the type-casting** that we would have to use with the `Object` class.

```java
public class Print {
    Object value;

    public Object getPrintValue() {
        return value;
    }

    public void setPrintValue(Object value) {
        this.value = value;
    }
}
```

Since `Object` is the parent of every class, we used it here. Now `value` can be of any type, i.e. String, Integer etc. The only issue is that we have to **type-cast** it as per our use.

```java
public class Main {
    public static void main(String args[]) {
        Print printObj1 = new Print();
        printObj1.setPrintValue(1);
        Object printValue = printObj1.getPrintValue();
        // we cannot use printValue directly, we have to type-cast it, else it will be a compile time error
        if ((int) printValue == 1) {
            // do something
        }
    }
}
```

So we had to type-cast `printValue` to `int` to compare it with 1.

## 7. How to define generic classes

We can do it using `<T>`. This `T` can be any alphabet like A, B, C etc. Make the previous `Print` class generic:

```java
public class Print<T> {
    T value;

    public T getPrintValue() {
        return value;
    }

    public void setPrintValue(T value) {
        this.value = value;
    }
}
```

The generic type (in the above example `<T>`) can be **any non-primitive object**.

```java
public class Main {
    public static void main(String args[]) {
        Print<Integer> printObj1 = new Print<Integer>();
        printObj1.setPrintValue(1);
        Integer printValue = printObj1.getPrintValue();     // no type-cast needed
        if (printValue == 1) {
            // do something
        }
    }
}
```

Therefore, while creating `printObj1` we replaced `T` by `Integer`, making it an `Integer` type.

### Inheritance in generic classes

**1) Non-generic subclass**

```java
public class ColorPrint extends Print<String> {
}
```

Here we have extended / inherited a generic class in a non-generic subclass. While extending a generic class into a non-generic subclass, **we have to define the type of `T` at the time of extending itself**.

```java
public class Main {
    public static void main(String args[]) {
        ColorPrint colorPrintObj = new ColorPrint();
        colorPrintObj.setPrintValue("2");
    }
}
```

**2) Generic subclass**

```java
public class ColorPrint<T> extends Print<T> {
}
```

```java
public class Main {
    public static void main(String args[]) {
        ColorPrint<String> colorPrintObj = new ColorPrint<>();
        colorPrintObj.setPrintValue("2");
    }
}
```

So for a generic subclass, we can specify the type of `T` at the time of object creation.

### More than one generic type

We can create as many generic parameters as we want, i.e. `ClassName<T1, T2, T3, ... Tn>`.

```java
public class Pair<K, V> {
    private K key;
    private V value;

    public void put(K key, V value) {
        this.key = key;
        this.value = value;
    }

    public K getKey() { return key; }
    public V getValue() { return value; }
}
```

```java
public class Main {
    public static void main(String args[]) {
        Pair<String, Integer> pairObj = new Pair<>();
        pairObj.put("hello", 1243);
    }
}
```

Here we have used two generic parameters. Also both syntaxes are right:

```java
Pair<String, Integer> object = new Pair<String, Integer>();
Pair<String, Integer> object = new Pair<>();      // diamond: the type is inferred
```

## 8. Generic method

What if we only want to make a **method** generic, not the complete class? We can write generic methods too.
- The **type parameter should be before the return type** of the method declaration.
- The type parameter **scope is limited to the method only**.

```java
public class GenericMethod {

    public <K, V> void printValue(Pair<K, V> pair1, Pair<K, V> pair2) {
        if (pair2.getKey().equals(pair2.getKey())) {
            // do something
        }
    }
}
```

A generic method with a single generic parameter:

```java
public class Print {

    public <T> void setValue(T busObject) {
        // do something
    }
}

public class Main {
    public static void main(String args[]) {
        Print printObj = new Print();
        printObj.setValue(new Bus());
    }
}
```

## 9. Raw type object

A raw type is the **name of a generic class or interface without any type argument**.

```java
public class Print<T> {
    T value;
    public T getPrintValue() { return value; }
    public void setPrintValue(T value) { this.value = value; }
}

public class Main {
    public static void main(String args[]) {
        Print<String> parametrizedTypePrintObject = new Print<>();

        // internally it passes Object as parametrized type.
        Print rawTypePrintObject = new Print();
        rawTypePrintObject.setPrintValue(1);
        rawTypePrintObject.setPrintValue("hello");
    }
}
```

So while creating the object, we didn't pass any type as the parameterized type. Therefore, internally it passes `Object` as the parameterized type, so `rawTypePrintObject` is a **raw type object**. (It compiles with an "unchecked" warning and loses all the type safety.)

## 10. Bounded generics

Can be used at a generic class and method. It is used to **restrict what objects we can pass** for this type parameter.

- **Upper bound** (`<T extends Number>`) means `T` can be of type `Number` or its subclass only. Here, instead of a superclass (in this example `Number`) we can have an interface too.
- **Multi bound.**

### Upper bound

```java
public class Print<T extends Number> {
    T value;

    public T getPrintValue() { return value; }
    public void setPrintValue(T value) { this.value = value; }
}
```

So now only `Number` or its child / subclasses can be used as the type: `Integer`, `Long`, `Double`, `Float`, `Short`, `Byte`, `BigDecimal`, `BigInteger`, `AtomicInteger`, `AtomicLong` and so on.

```java
Print<Integer> parametrizedTypePrintObject = new Print<Integer>();   // correct, since Integer is a child class of Number
Print<String>  wrong = new Print<>();                                  // incorrect, as String is not a child class of Number
```

### Multi bound

`<T extends Superclass & Interface1 & InterfaceN>`
- The **first restrictive type should be a concrete class**.
- The 2nd, 3rd and so on can be interfaces.

```java
public class A extends ParentClass implements Interface1, Interface2 {
}
```

If I want exactly the above as my type parameter, it will be:

```java
public class Print<T extends ParentClass & Interface1 & Interface2> {
    T value;

    public T getPrintValue() { return value; }
    public void setPrintValue(T value) { this.value = value; }
}
```

So the code below will work fine:

```java
public class Main {
    public static void main(String args[]) {
        A obj = new A();
        Print<A> printObj = new Print<>();
    }
}
```

## 11. Wildcards

- **Upper bounded wildcard:** `<? extends UpperBoundClassName>`, i.e. the class name and below.
- **Lower bounded wildcard:** `<? super LowerBoundClassName>`, i.e. the class name and above.
- **Unbounded wildcard:** `<?>`, any type, but you can only read (as `Object`).

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-06.png)

All the examples below use these classes:

```java
class Vehicle { }
class Bus extends Vehicle { }
class Car extends Vehicle { }
class MiniBus extends Bus { }
class DoubleDecker extends Bus { }
```

```
Object
  └── Vehicle
        ├── Car
        └── Bus
              ├── MiniBus
              └── DoubleDecker
```

### 11.1 The problem: a `List<Bus>` is NOT a `List<Vehicle>`

For normal objects, a child can go where the parent is expected, because a `Bus` **IS-A** `Vehicle`:

```java
Vehicle vehicleOb = new Vehicle();
Bus busObj = new Bus();
vehicleOb = busObj;           // ok
```

But for lists (and every generic type) this does **not** work:

```java
List<Vehicle> vehicleList = new ArrayList<>();
List<Bus> busList = new ArrayList<>();

vehicleList = busList;        // NO: List<Bus> cannot be converted to List<Vehicle>
busList = vehicleList;        // NO
```

**Why does Java forbid it? Imagine it were allowed:**

```java
List<Bus> busList = new ArrayList<>();
List<Vehicle> vehicleList = busList;   // imagine Java allowed this (both now point to the SAME list)
vehicleList.add(new Car());            // fine for a List<Vehicle>: a Car is a Vehicle
Bus bus = busList.get(0);              // BOOM: busList now contains a Car, not a Bus!
```

A bus-only list would secretly contain a car. To make this impossible, Java says: **even though `Bus` is a child of `Vehicle`, `List<Bus>` is NOT a child of `List<Vehicle>`.** They are two unrelated types.

- `busList = vehicleList` is invalid because a `vehicleList` may already contain cars, and `busList` must contain only buses.
- `vehicleList = busList` is invalid because through `vehicleList` you could add a car into what is really a bus list (the "BOOM" above).

**The pain this causes:**

```java
static void printAll(List<Vehicle> vehicles) { ... }

printAll(busList);   // compile error, even though every Bus is a Vehicle!
```

We want **one method** that can work with a `List<Bus>`, a `List<Car>` and a `List<Vehicle>`. **Wildcards solve this.**

### 11.2 One idea to remember first: what `?` means

`?` means **"a list of some specific type, but I don't know which one."**

Because the compiler does not know the real type, it only allows operations that are **safe for every type `?` could possibly be**. Every rule below follows from this one idea.

**Two different things, don't mix them up:**

1. The bound (`extends Bus` / `super Bus`) tells you **which lists can be passed** to the method.
2. What you can **add** is a separate question, answered by one test:

> **The add test:** list every type of list that could have been passed. An object can be added **only if it fits in every one of those lists**. If it fails in even one, the compiler blocks it.

### 11.3 `? extends Vehicle`: the list GIVES you Vehicles (read)

`List<? extends Vehicle>` means: a list of `Vehicle`, **or** of any child of `Vehicle` (`Bus`, `Car`, ...).

| You pass | Allowed? |
|---|---|
| `List<Vehicle>` | ✅ |
| `List<Bus>` | ✅ |
| `List<Car>` | ✅ |
| `List<Object>` | ❌ (`Object` is above `Vehicle`) |

**Reading is allowed.** Whatever the list really is (`List<Bus>`, `List<Car>` or `List<Vehicle>`), every element in it **IS-A** `Vehicle`. So taking an element out as a `Vehicle` is always safe.

**Adding is NOT allowed** (except `null`). The list might really be a `List<Car>`. If you could add a `Bus`, a car list would contain a bus. The compiler does not know which list it is, so it refuses every add.

```java
static void printAll(List<? extends Vehicle> vehicles) {
    for (Vehicle v : vehicles) {          // ✅ read: every element is at least a Vehicle
        System.out.println(v);
    }
    // vehicles.add(new Bus());           // ❌ compile error: the list might be a List<Car>
}

printAll(busList);       // ✅ List<Bus>
printAll(carList);       // ✅ List<Car>
printAll(vehicleList);   // ✅ List<Vehicle>
```

**Think of it as:** a box labelled "some kind of vehicle". You can safely **take out** vehicles. You cannot **put in** anything, because you don't know if it is the bus box or the car box.

### 11.4 `? super Bus`: the list TAKES your Buses (write)

`List<? super Bus>` means: a list of `Bus`, **or** of any parent of `Bus` (`Vehicle`, `Object`).

| You pass | Allowed? |
|---|---|
| `List<Bus>` | ✅ |
| `List<Vehicle>` | ✅ |
| `List<Object>` | ✅ |
| `List<Car>` | ❌ (`Car` is not `Bus` or above it) |

**Adding a `Bus` is allowed.** Whatever the list really is (`List<Bus>`, `List<Vehicle>` or `List<Object>`), a `Bus` fits in it. So adding a `Bus` (or a child of `Bus`) is always safe.

**Adding a `Car` is NOT allowed.** The list might really be a `List<Bus>`.

**Adding a `Vehicle` is NOT allowed either**, even though `Vehicle` is a parent of `Bus`. The list might really be a `List<Bus>`, and a plain `Vehicle` is not a `Bus`. (`? super Bus` means the **list** can be of a parent type. The **objects** you add must still be a `Bus` or a child of `Bus`.)

**Reading gives you only `Object`.** The list might be a `List<Object>` that holds strings, numbers, anything. The only type that is guaranteed is `Object`.

```java
static void addTwoBuses(List<? super Bus> list) {
    list.add(new Bus());                  // ✅ a Bus fits in List<Bus>, List<Vehicle> and List<Object>
    list.add(new Bus());
    list.add(new MiniBus());              // ✅ a MiniBus IS-A Bus, so it fits too
    // list.add(new Car());               // ❌ compile error: the list might be a List<Bus>
    // list.add(new Vehicle());           // ❌ compile error: the list might be a List<Bus>
    Object first = list.get(0);           // ✅ read, but only as Object
    // Bus b = list.get(0);               // ❌ compile error: it might not be a Bus
}

addTwoBuses(busList);       // ✅ List<Bus>
addTwoBuses(vehicleList);   // ✅ List<Vehicle>
addTwoBuses(objectList);    // ✅ List<Object>
```

The same works with `Vehicle` as the bound. `List<? super Vehicle>` accepts `List<Vehicle>` and `List<Object>`. Since `Vehicle` isn't inheriting anything, `Object` is the only type above it:

```java
public void setPrintValues(List<? super Vehicle> vehicleList) { }

List<Object> objList = new ArrayList<>();
printObj.setPrintValues(objList);       // ✅
```

**Think of it as:** a box that can hold "buses or anything more general". You can always **put in** a bus. When you **take out**, you only know it is "some object".

### 11.5 Same bound, side by side: `? extends Bus` vs `? super Bus`

- `List<? extends Bus>` → the list passed in is `List<Bus>` or a list of a **child** of `Bus` (`List<MiniBus>`, `List<DoubleDecker>`).
- `List<? super Bus>` → the list passed in is `List<Bus>` or a list of a **parent** of `Bus` (`List<Vehicle>`, `List<Object>`).

Now apply the add test to each.

**`List<? extends Bus>`: why you CANNOT add anything**

The method might have received any of these:

| List actually passed | Can it hold a `Bus`? | Can it hold a `MiniBus`? |
|---|---|---|
| `List<Bus>` | ✅ | ✅ |
| `List<MiniBus>` | ❌ (a plain Bus is not a MiniBus) | ✅ |
| `List<DoubleDecker>` | ❌ | ❌ (a MiniBus is not a DoubleDecker) |

No object fits in **every** row, so Java blocks every add (only `null` is allowed). A parent like `Vehicle` fails in every row, so it can't be added either.

**Reading is safe:** in every row, whatever is inside **is a `Bus`**, so `Bus b = list.get(0);` works.

```java
static void readBuses(List<? extends Bus> list) {
    Bus b = list.get(0);         // ✅ everything inside is at least a Bus
    // list.add(new Bus());      // ❌ the list might be a List<MiniBus>
    // list.add(new MiniBus());  // ❌ the list might be a List<DoubleDecker>
    // list.add(new Vehicle());  // ❌ a Vehicle fits in none of them
}
```

**`List<? super Bus>`: why you CAN add a Bus**

The method might have received any of these:

| List actually passed | Can it hold a `Bus`? | Can it hold a `MiniBus`? | Can it hold a `Vehicle`? |
|---|---|---|---|
| `List<Bus>` | ✅ | ✅ | ❌ |
| `List<Vehicle>` | ✅ | ✅ | ✅ |
| `List<Object>` | ✅ | ✅ | ✅ |

`Bus` and `MiniBus` fit in **every** row, so Java allows adding them. `Vehicle` fails in the first row, so it is blocked.

**Reading gives only `Object`:** the list might be a `List<Object>` holding anything, so `Object` is the only type Java can promise.

**In one line each:**
- `? extends Bus`: the list could be **narrower** than `Bus` (e.g. MiniBus-only), so nothing is safe to add. Everything inside is a Bus, so **read**.
- `? super Bus`: the list is **at least as wide** as `Bus`, so a Bus always fits. **Add** a Bus (or its children), but read only as `Object`.

### 11.6 `?` (unbounded): any list, read as `Object`

`List<?>` accepts a list of **any** type. Mostly used when my method only needs what the `Object` class provides (`toString()`, `equals()`, `hashCode()`) or list methods that don't care about the type (`size()`, `isEmpty()`, `clear()`).

```java
public static void printAll(List<?> list) {
    for (Object o : list) {
        System.out.println(o);        // can read as Object, cannot add anything (except null)
    }
}

printAll(List.of(1, 2, 3));       // ✅ List<Integer>
printAll(List.of("a", "b"));      // ✅ List<String>
```

### 11.7 Which one should I use? The PECS rule

**PECS = Producer `extends`, Consumer `super`.**

- The list **produces** (gives) items to your method? Use `? extends T`.
- The list **consumes** (takes) items from your method? Use `? super T`.
- Both read and write? Use a plain `List<T>`, no wildcard.

The classic example is copying. The JDK's own `Collections.copy` is written exactly like this:

```java
//                      source: gives items    destination: takes items
static <T> void copy(List<? extends T> src, List<? super T> dest) {
    for (T item : src) {
        dest.add(item);
    }
}

copy(busList, vehicleList);   // ✅ T = Bus: read Buses from busList, add them into vehicleList
```

### 11.8 Summary table

| Wildcard | Which lists can be passed | Reading gives you | You can add |
|---|---|---|---|
| `List<? extends Vehicle>` | `Vehicle`, `Bus`, `Car` | `Vehicle` | nothing (only `null`) |
| `List<? extends Bus>` | `Bus`, `MiniBus`, `DoubleDecker` | `Bus` | nothing (only `null`) |
| `List<? super Bus>` | `Bus`, `Vehicle`, `Object` | `Object` only | `Bus` (and its children, e.g. `MiniBus`) |
| `List<?>` | any | `Object` only | nothing (only `null`) |
| `List<Vehicle>` (no wildcard) | only `Vehicle` | `Vehicle` | any `Vehicle` |

### 11.9 Wildcard vs generic type parameter

A question arises: can't we use a generic type parameter in place of wildcards to achieve the functionality? Let's create one wildcard method and one generic type method:

```java
public class Print {

    // wildcard method
    public void computeList(List<? extends Number> source, List<? extends Number> destination) {
    }

    // generic type method
    public <T extends Number> void computeList1(List<T> source, List<T> destination) {
    }
}
```

- Wildcards are a bit **less restrictive** as compared to a generic type. In the above, we can give 2 different types of lists as source and destination for the wildcard, but for the generic method we have to give the same type of list for source and destination.
- With a wildcard we have a **lower bound** as well, i.e. we can use `super`, but in a generic method we can't do so.

```java
List<Integer> wildCardIntegerSourceList = new ArrayList<>();
List<Float> wildCardIntegerDestinationList = new ArrayList<>();

Print printObj = new Print();
printObj.computeList(wildCardIntegerSourceList, wildCardIntegerDestinationList);     // OK
printObj.computeList1(wildCardIntegerSourceList, wildCardIntegerDestinationList);    // compile error: T cannot be both Integer and Float
```

Since `computeList1` is a generic method and it needs the same types as parameters, there is a compilation error in case of different types.

**In simple words:** a `List<Bus>` is not a `List<Vehicle>`, otherwise someone could sneak a `Car` into the bus list. Wildcards let one method accept a whole family of lists, safely. Use `? extends` when you only **read** from the list (you get the bound type out, you can't add). Use `? super` when you only **write** into it (you can add the bound type, you read only `Object`). Use `?` when the type doesn't matter at all.

## 12. Type erasure

Whatever code we write, when the bytecode is generated, the type parameters are all replaced by the actual types (`Object` or the bound).

**Generic class erasure**

```java
// what we write
public class Print<T> {
    T value;
    public void setValue(T val) { this.value = val; }
}

// what the bytecode has
public class Print {
    Object value;
    public void setValue(Object val) { this.value = val; }
}
```

**Generic class bound-type erasure**

```java
// what we write
public class Print<T extends Number> {
    T value;
    public void setValue(T val) { this.value = val; }
}

// what the bytecode has
public class Print {
    Number value;
    public void setValue(Number val) { this.value = val; }
}
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/10_11_Classes_and_Generic_Classes_Notes-07.png)

**Generic method erasure**

```java
// what we write
public class Print {
    public <T> void setValue(T val) { System.out.println("do something"); }
}

// what the bytecode has
public class Print {
    public void setValue(Object val) { System.out.println("do something"); }
}
```

**Generic bound-type method erasure**

```java
// what we write
public class Print {
    public <T extends Bus> void setValue(T val) { System.out.println("do something"); }
}

// what the bytecode has
public class Print {
    public void setValue(Bus val) { System.out.println("do something"); }
}
```

**In simple words:** generics are a compile-time safety net. You write `Print<Integer>` and the compiler makes sure only integers go in and no casting is needed when they come out. After compiling, the `T` is erased and the JVM just sees `Object` (or the bound like `Number`). Bounds (`extends`) restrict which types are allowed, and wildcards (`?`) let a method accept a family of types: `? extends X` to read, `? super X` to write.

---

<!-- nav -->
⬅ [09 Java Memory Management and Garbage Collector](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/09_Memory_Management_and_Garbage_Collector_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [12–13 Enum, POJO, Singleton and Immutable Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md) ➡
<!-- nav -->
