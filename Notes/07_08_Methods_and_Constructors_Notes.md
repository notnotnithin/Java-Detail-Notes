# Methods and Constructors in Java (Java #7, #8)

<!-- nav -->
⬅ [06 Java Variables – Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [09 Java Memory Management and Garbage Collector](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/09_Memory_Management_and_Garbage_Collector_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1KEMCFaA5phnL1qneiWPPsSeDGoRqFyWK/view?usp=drive_link

# Part A – Methods in Java

## 1. What is a method?

- A method is used to **perform a certain task**.
- It is a **collection of instructions** that performs a specific task.
- It brings **code readability and re-usability**.

```java
public class Calculation {

    public int sum(int val1, int val2) {
        int total = val1 + val2;                                   // instruction 1
        // doing some logging stuff                                // instruction 2
        System.out.println("addition of val1 and val2 is:" + total);
        return total;                                              // instruction 3
    }

    public int getPriceOfPen() {
        int capPrice = 2;
        int penBodyPrice = 5;
        int totalPenPrice = sum(capPrice, penBodyPrice);           // re-using sum()
        return totalPenPrice;
    }
}
```

Here `sum` is a method which takes 2 arguments and returns the addition of both the numbers. Since we reuse the code of the method to perform the addition, it provides **re-usability**.

**In simple words:** a method is a named block of steps. Write it once, call it as many times as you want.

## 2. How to declare a method

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/07_08_Methods_and_Constructors_Notes-01.png)

```java
public int sum(int a, int b) throws Exception {
    // method body
    return a + b;
}
```

### Access specifiers
Define the accessibility of a method, i.e. **who can use the method**. There are 4 types in Java:

| Specifier | Who can access |
|---|---|
| **public** | Any class in any package. |
| **private** | Methods only in the same class. |
| **protected** | Other classes in the same package, or sub-classes in a different package. |
| **default** | Only classes in the same package. If we do not mention anything, Java uses the default access specifier. |

### Return type
- It tells **what type the method will return** after computation. If the method doesn't return anything, `void` is used.
- Use a class name or a primitive data type as the return type of the method.

### Method name
- It should be a **verb** (or some kind of action).
- It should start with a small letter and follow camelCase in case of multiple words.

### Method parameters
- A list of variables that will be used in the method.
- The parameter list can be blank too.

### Method body
- The method body gets finished when you call `return` in the middle.
- It gets finished when it reaches the end.
- We can also stop a method with `return` even for a `void` return type.

```java
class Greeter {
    void greet(String name) {
        if (name == null) {
            return;                   // stops a void method early
        }
        System.out.println("Hello " + name);
    }
}
```

## 3. Types of methods

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/07_08_Methods_and_Constructors_Notes-02.png)

### System defined methods
Methods which are already defined and ready to use in Java, like `Math.sqrt()`.

### User defined methods
Methods which the programmer creates based upon the program necessity.

### Overloaded method
- More than one method with the **same name** is created in the **same class**.
- An overloaded method only gets differentiated based on **arguments**. So the name should be the same, the arguments should be different, and the **return type is not even considered**.

```java
public class Invoice {

    void getInvoice() {
        System.out.println("inside invoice method");
        return;
    }

    void getInvoice(String z) {
    }

    int getInvoice(int a) {
        // doing some other stuff
        return a;
    }

    void getInvoice(int a, int b) {
        // something else
    }

    public void printInvoice() {
        getInvoice();                 // picks the no-argument version
    }
}
```

### Overridden method
A sub-class / child class has the **same method as the parent class**.

```java
class Parent {
    void show() { System.out.println("parent"); }
}
class Child extends Parent {
    @Override
    void show() { System.out.println("child"); }
}
```

### Static methods
- These methods are **associated with the class**.
- Can be called just with the class name.
- Static methods **cannot access non-static instance variables and methods**.
- Static methods **cannot be overridden**.

When to declare a method static:
- Methods which do **not modify the state of the object** can be declared static.
- **Utility methods** which do not use any instance variable and compute only on arguments.
- Example: the Factory design pattern.

```java
class MathUtil {
    static int square(int x) {        // uses only its argument
        return x * x;
    }
}

int result = MathUtil.square(5);      // called with the class name, no object needed
```

### Final methods
A final method **cannot be overridden** in Java. It is so because a final method means its implementation cannot be changed. If a child class cannot change its implementation, there is no use of overriding.

```java
class Bank {
    final void rules() { System.out.println("fixed rules"); }
}
class MyBank extends Bank {
    // void rules() { }    // compile error: cannot override final method
}
```

### Abstract method
- It is defined **only in an abstract class**.
- Only the **method declaration** is done.
- Its implementation is done in the **child classes**.

```java
abstract class Shape {
    abstract double area();           // declaration only
}
class Circle extends Shape {
    double r = 2;
    double area() { return Math.PI * r * r; }   // child implements it
}
```

### Variable arguments (varargs)
- A variable number of inputs in the parameter.
- **Only one** variable argument can be present in the method.
- It **should be the last argument** in the list.
- Used when we don't know the number of arguments.

```java
class Calculation {
    static int carPrice = 40;

    public int sum(int a, int... variable) {
        int output = 0;
        for (int var : variable) {
            output = output + var;
        }
        return output;
    }
}

public class Main {
    public static void main(String[] args) {
        Calculation calculationObj = new Calculation();
        System.out.println(calculationObj.sum(3));                                  // 0
        System.out.println(calculationObj.sum(3, 8, 9, 10));                        // 27
        System.out.println(calculationObj.sum(3, 8, 9, 10, 3, 3, 2, 2, 2, 2, 2));   // 43
    }
}
```

So while calling, we can give any number of arguments. (Note that `a` is not added in the total, only the varargs are.)

**In simple words:** overloading = same name, different parameter list, chosen at compile time. Overriding = child redefines parent's method. Static = belongs to the class, not an object. Final = cannot be changed by children. Abstract = just a promise, children must fill in the body. Varargs = "give me as many numbers as you like".

# Part B – Constructors in Java

## 4. What is a constructor?

- It is used to **create an instance / initialise the instance variables**.
- It's similar to a method except:
  - **Name:** the constructor name is the same as the class name.
  - **Return type:** a constructor does not have any return type.
  - A constructor **cannot be `static`, `final`, `abstract` or `synchronized`**.
- The **`new` keyword tells Java to call the constructor**.

### Why is the constructor name the same as the class name?
It is always the same as the class name because it is easy to identify, and there is no return type because implicitly Java adds the class as the return type.

### Why do constructors not have a return type?
There can be methods with the same name and even the class as return type, but they cannot be called constructors as they do not obey the rules of a constructor, i.e. same name without a return type.

```java
class Demo {
    Demo() { }                 // constructor: same name, no return type
    void Demo() { }            // NOT a constructor: it is an ordinary method that happens to have the same name
}
```

### Why can't a constructor be final?
Constructors are different from usual methods and cannot be inherited. So it doesn't make sense to make them final, because `final` is used to prevent overriding, and if constructors cannot be inherited then there is no requirement for final.

### Why can't a constructor be abstract?
For an abstract method, the responsibility of implementation is of the child class. But constructors can't even be inherited, so there is no point in making them abstract.

### Why can't a constructor be static?
Static methods can only access static variables and other static methods, so it won't be able to initialise the instance variables. We also won't be able to use constructor chaining and call `super()`.

### Can we define a constructor in an interface?
No, because we cannot create an object of an interface, so there is no point of a constructor.

## 5. Types of constructors

### 5.1 Default constructor
When we do not define a constructor, Java internally provides a constructor which is known as the default constructor. The default constructor also sets default values for all the instance variables. It is added **only when we do not define a constructor**.

### 5.2 No-argument constructor
A constructor that does not take any argument. It is very similar to the default constructor, but we are defining it instead of Java.

### 5.3 Parameterised constructor
It takes arguments and assigns the instance variables with those parameters. We can initialise one or multiple instance variables using a parameterised constructor. For the variables where we don't provide any argument, they will be instantiated with default values.

### 5.4 Constructor overload
We can create multiple constructors with different parameters.

### 5.5 Private constructor
We can create a private constructor and no one outside the class will be able to call it. This is used usually in the **Singleton** design pattern. To create an object of a class having a private constructor, we can create another **static method** to create the object and then call that method using the class name.

```java
class Employee {
    String name;
    int empId;

    Employee() { }                                   // no-argument constructor (we defined it, so Java adds no default one)

    Employee(int empId) {                            // parameterised: name keeps its default (null)
        this.empId = empId;
    }

    Employee(String name, int empId) {               // constructor overload
        this.name = name;
        this.empId = empId;
    }
}

class Config {
    private static Config instance;

    private Config() { }                             // private constructor: nobody outside can call new Config()

    static Config getInstance() {                    // static method creates / returns the object
        if (instance == null) {
            instance = new Config();
        }
        return instance;
    }
}

public class ConstructorDemo {
    public static void main(String[] args) {
        Employee e1 = new Employee();                // name = null, empId = 0
        Employee e2 = new Employee(7);               // name = null, empId = 7
        Employee e3 = new Employee("sj", 10);
        System.out.println(e1.name + " " + e1.empId);
        System.out.println(e2.name + " " + e2.empId);
        System.out.println(e3.name + " " + e3.empId);

        Config c = Config.getInstance();             // via class name
        System.out.println(c == Config.getInstance());   // true: same object
    }
}
```

## 6. Constructor chaining

It means that we can **call one constructor in another constructor**. This is done using `this()` and `super()`. To chain a constructor within the **same class**, `this()` is used.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/07_08_Methods_and_Constructors_Notes-03.png)

```java
public class Calculation {
    String name;
    int empID;

    Calculation() {
        this(10);                       // calls Calculation(int)
    }

    Calculation(int empID) {
        this("sj", empID);              // calls Calculation(String, int)
    }

    Calculation(String name, int empID) {
        this.name = name;
        this.empID = empID;
    }

    public static void main(String[] args) {
        Calculation c = new Calculation();
        System.out.println(c.name + " " + c.empID);   // sj 10
    }
}
```

Here we called another constructor within a constructor using `this()`.

### Using `super()`
- The constructor of a child class **always invokes the constructor of the parent class first** and then invokes its own constructor.
- This is done using `super()`, so if we explicitly don't add `super()` in the child constructor, then Java adds it internally.

So `this()` and `super()` are used for constructor chaining.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/07_08_Methods_and_Constructors_Notes-04.png)

- If the parent class has a **parameterised constructor** (and no no-argument one), then we have to mandatorily pass an argument to `super()` to call the parent class's parameterised constructor.

```java
class Vehicle {
    Vehicle() {
        System.out.println("Vehicle constructor");
    }
}

class Car extends Vehicle {
    Car() {
        // super();  is added by Java here automatically
        System.out.println("Car constructor");
    }
}

class Person {
    String name;
    Person(String name) {                // only a parameterised constructor
        this.name = name;
    }
}

class Student extends Person {
    Student(String name) {
        super(name);                     // mandatory: Person has no no-arg constructor
    }
}

public class SuperDemo {
    public static void main(String[] args) {
        new Car();                       // prints "Vehicle constructor" then "Car constructor"
        System.out.println(new Student("Asha").name);
    }
}
```

**In simple words:** a constructor is the special method that builds an object. Its name is the class name and it has no return type. If you write none, Java gives you an empty one. `this(...)` calls another constructor of the same class, `super(...)` calls the parent's constructor, and the parent part is always built first.

---

<!-- nav -->
⬅ [06 Java Variables – Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [09 Java Memory Management and Garbage Collector](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/09_Memory_Management_and_Garbage_Collector_Notes.md) ➡
<!-- nav -->
