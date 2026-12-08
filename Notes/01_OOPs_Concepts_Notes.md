# OOPs Concepts in Java (Java #1)

<!-- nav -->
[Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [02–03 How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02_03_How_Java_Program_Works_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1eg_I2kdII2_KPtzGifky-YEvFcgaCX4H/view?usp=drive_link

## 1. OOPs overview

- OOPs means **Object Oriented Programming**.
- Here, **object means a real-world entity** like a Car, ATM, Bike etc.

| Procedural programming | OOPs |
|---|---|
| Program is divided into parts called **functions**. | Program is divided into **objects**. |
| Doesn't provide a way to hide data. It gives importance to functions and data moves freely. | Objects provide **data hiding**. It gives importance to data. |
| Overloading is not possible. | Overloading is possible. |
| Inheritance is not possible. | Inheritance is possible. |
| Code reusability is not present. | Code reusability is present. |
| e.g. Pascal, C, FORTRAN | e.g. Java, C#, Python, C++ |

**In simple words:** in procedural code you write a pile of functions and the data just floats around for any function to change. In OOPs you group the data and the functions that work on it into one object, and the object decides who may touch its data.

## 2. Objects and classes

An object has two things:
- **Properties or state**
- **Behavior or function**

Examples:
- **Dog** is an object because it has properties like age, colour, breed, and behavior like bark, sleep, eat.
- **Car** is an object because it has properties like colour, type, brand, weight, and behavior like apply brake, drive, increase speed.

A **class** is a blueprint (skeleton) of an object.
- To create an object, a class is required.
- The class provides the template from which an object can be created.
- From one class we can create **multiple objects**.
- To create a class, use the keyword `class`.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-01.png)

```java
class Student {
    // data variables
    int age;
    String name;
    String address;

    // data methods
    void updateAddress(String newAddress) {
        this.address = newAddress;
    }

    int getAge() {
        return age;
    }
}
```

Now create an object of type `Student`:

```java
Student engStu = new Student();
engStu.updateAddress("Bangalore");
System.out.println(engStu.getAge());   // 0 (default value of int)
```

**In simple words:** the class is the cookie cutter, the object is the cookie. One cutter, as many cookies as you like. Variables inside the class describe the object, methods describe what it can do.

## 3. The four pillars of OOPs

### 3.1 First pillar – Data abstraction

- It **hides the internal implementation** and shows only the **essential functionality** to the user.
- It can be achieved through **interfaces and abstract classes**.

Examples:
- **Car:** we only show the BRAKE pedal, and if we press it the car speed reduces. But HOW? That is ABSTRACTED from us.
- **Cellphone:** how a call is made is ABSTRACTED from us.

Advantage of abstraction: it **increases security and confidentiality**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-02.png)

```java
interface Car {
    void applyBrake();
    void incSpeed();
    void handBrake();
}

class CarImp implements Car {
    public void applyBrake() {
        // step-1
        // step-2
        // step-3 ... all hidden from the user
        System.out.println("Car stops");
    }
    public void incSpeed()  { System.out.println("Speed increased"); }
    public void handBrake() { System.out.println("Handbrake on"); }
}

public class AbstractionDemo {
    public static void main(String[] args) {
        Car car = new CarImp();
        car.applyBrake();   // user only knows the result
    }
}
```

When the user calls `applyBrake()`, internally it invokes step-1, step-2 and so on, but all that is hidden from the user. Ultimately the car stops. This improves security, as the user is not aware of the internal functionality and only knows about the result.

**In simple words:** you press the brake pedal, you don't need to know about hydraulics. The interface is the pedal, the implementation class is everything behind it.

### 3.2 Second pillar – Data encapsulation

- Encapsulation **bundles the data and the code working on that data in a single unit**.
- Also known as **DATA-HIDING**.
- Steps to achieve encapsulation:
  1. Declare the variables of a class as **private**.
  2. Provide **public getters and setters** to modify and view the values of the variables.
- Advantages:
  - Loosely coupled code
  - Better access control and security

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-03.png)

```java
class Dog {
    private String colour;

    public String getColour() {
        return this.colour;
    }

    public void setColour(String colour) {
        this.colour = colour;
    }
}

public class EncapsulationDemo {
    public static void main(String[] args) {
        Dog lab = new Dog();
        lab.setColour("black");
        System.out.println(lab.getColour());   // black
        // lab.colour = "white";   // compile error: colour is private
    }
}
```

Here we haven't given direct access to the variable `colour` of class `Dog`. Instead we did it with the help of the getter and setter, which in turn have access to the variable.

**In simple words:** keep the data in a locked box (private) and give out a small window (getter/setter) to look at it or change it. Because everything goes through the window, the class can check or reject bad values later without anybody else's code breaking.

### 3.3 Third pillar – Inheritance

- It is the capability of a class to **inherit properties from its parent class**.
- It can inherit both **functions and variables**, so we don't have to write them again in the child class.
- Can be achieved using the **`extends`** keyword or through an interface.
- Advantages:
  - Code reusability
  - We can achieve polymorphism using inheritance

```java
class Vehicle {
    boolean engine;

    boolean getEngine() {
        return this.engine;
    }
}

class Car extends Vehicle {
    String type;

    String getCarType() {
        return this.type;
    }
}

public class InheritanceDemo {
    public static void main(String[] args) {
        Car swift = new Car();
        swift.getEngine();          // works: inherited from Vehicle
        swift.getCarType();         // works

        Vehicle vehicle = new Vehicle();
        // vehicle.getCarType();    // should not work: parent does not know child's methods
    }
}
```

`swift` is an object of `Car`, which extends `Vehicle`, hence it can call `getEngine()`. The reverse isn't possible.

**Types of inheritance**

- **Single inheritance:** Class A → Class B
- **Multilevel inheritance:** Class A → Class B → Class C
- **Hierarchical inheritance:** Class A → Class B and Class A → Class C
- **Multiple inheritance:** Class C extends both A and B. This is **not supported in Java** because of the **diamond problem**, but there is a workaround using interfaces.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-04.png)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-05.png)

```java
class A { }
class B extends A { }          // single
class C extends B { }          // multilevel (A -> B -> C)
class D extends A { }          // hierarchical (A -> B and A -> D)

// Multiple inheritance of classes is NOT allowed:
// class E extends B, D { }    // compile error

// Workaround: a class can implement many interfaces
interface Flyer { void fly(); }
interface Swimmer { void swim(); }

class Duck implements Flyer, Swimmer {
    public void fly()  { System.out.println("Duck flies"); }
    public void swim() { System.out.println("Duck swims"); }
}
```

**In simple words:** a child class gets everything the parent has, then adds its own. A class can have only one parent class, because with two parents that both define the same method, Java would not know which one to use (the diamond problem). Interfaces are the way out.

### 3.4 Fourth pillar – Polymorphism

- **Poly** means "many" and **morphism** means "form".
- The **same method behaves differently in different situations**.
- Examples:
  - A person can be a father, husband, employee etc.
  - Water can be liquid, solid or gas.
- Types of polymorphism:
  - **Compile-time / static polymorphism / method overloading**
  - **Run-time / dynamic polymorphism / method overriding**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-06.png)

**Method overloading** – same name, different parameters. The method to call is picked based on the parameters.

```java
class Sum {
    int doSum(int a, int b) {
        return a + b;
    }

    int doSum(int a, int b, int c) {
        return a + b + c;
    }
}

public class OverloadingDemo {
    public static void main(String[] args) {
        Sum s = new Sum();
        System.out.println(s.doSum(1, 2));      // 3
        System.out.println(s.doSum(1, 2, 3));   // 6
    }
}
```

**Method overriding** – the child class gives its own version of a parent method. Everything (arguments, return type, method name) is the same.

```java
class A {
    int getEngine() {
        return 1;
    }
}

class B extends A {
    @Override
    int getEngine() {
        return 2;
    }
}

public class OverridingDemo {
    public static void main(String[] args) {
        B obj = new B();
        System.out.println(obj.getEngine());   // 2

        A ref = new B();
        System.out.println(ref.getEngine());   // 2, decided at runtime
    }
}
```

Which method to call is decided at **runtime**, and this is known as method overriding.

**In simple words:** overloading = one name, several versions that differ in their parameters, and the compiler picks. Overriding = child replaces the parent's version, and the JVM picks at runtime based on the real object.

## 4. Relationships between classes

### Is-a relationship
- Achieved through **inheritance**.
- Example: **Dog is-a Animal**.
- Inheritance forms an is-a relation between its parent and child classes.

### Has-a relationship
- Whenever an **object is used in another class**, it's called a HAS-A relationship.
- The relationship could be one-to-one, one-to-many, many-to-many.
- Examples:
  - School has students
  - Bike has engine
  - School has classes
- **Association:** relationship between 2 different objects.
  - **Aggregation** – both objects can survive individually, which means the ending of one object will not end the other object.
  - **Composition** – the ending of one object will end the other object.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/01_OOPs_Concepts_Notes-07.png)

```java
class Engine {
    String type = "Petrol";
}

class Bike {
    private final Engine engine = new Engine();   // has-a (composition): engine is created and dies with the bike
}

class Teacher {
    String name;
    Teacher(String name) { this.name = name; }
}

class School {
    private final java.util.List<Teacher> teachers;   // has-a (aggregation): teachers exist outside the school too
    School(java.util.List<Teacher> teachers) { this.teachers = teachers; }
}
```

**In simple words:** inheritance says "is a", using another object inside says "has a". If the part can live without the whole (a teacher without a school) it is aggregation. If the part has no life without the whole (a room without its house) it is composition.

---

<!-- nav -->
[Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [02–03 How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02_03_How_Java_Program_Works_Notes.md) ➡
<!-- nav -->
