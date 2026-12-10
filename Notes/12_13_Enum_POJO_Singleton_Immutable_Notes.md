# Enum, POJO, Singleton and Immutable Classes (Java #12, #13)

<!-- nav -->
⬅ [10–11 Classes and Generic Classes in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10_11_Classes_and_Generic_Classes_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [14–15 Interfaces in Java – in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/14_15_Interfaces_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1MplD0GcXSgk1qCGQ7NFx4tWh8LDP_HtK/view?usp=drive_link

# Part A – POJO class

## 1. POJO class

- Stands for **"Plain Old Java Object"**.
- Contains variables and their getter and setter methods.
- The class should be public.
- A public default constructor.
- No annotations should be used like `@Table`, `@Entity`, `@Id` etc.
- It should not extend any class or implement any interface.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/12_13_Enum_POJO_Singleton_Immutable_Notes-01.png)

```java
public class Student {                 // public class with default public constructor
    int name;
    private int rollNumber;
    protected String address;          // variables

    public int getName() { return name; }
    public void setName(int name) { this.name = name; }

    public int getRollNumber() { return rollNumber; }
    public void setRollNumber(int rollNumber) { this.rollNumber = rollNumber; }

    public String getAddress() { return address; }
    public void setAddress(String address) { this.address = address; }
}
```

Whenever any request comes to our system, i.e. a component receives the data, it is advisable that we **map the request object to a POJO** which all other classes understand and use. If anything changes in the future, we only have to make the change to this POJO.

**In simple words:** a POJO is a plain data holder: private-ish fields with getters and setters, nothing fancy. Use it as the common shape of your data that every class in the app agrees on.

# Part B – Enum class

## 2. Enum class

- It has a collection of **CONSTANTS** (variables whose values cannot be changed).
- Its constants are **`static` and `final` implicitly** (we do not have to write it).
- It cannot extend any class, as it internally extends `java.lang.Enum`.
- It **can implement interfaces**.
- It can have variables, constructor, methods.
- It cannot be instantiated from outside (its constructor is private only, even if you give default, in bytecode it makes it private).
- No other class can extend an enum class.
- It can have an **abstract method**, and all the constants should implement that abstract method.

### 2.1 Normal enum class

```java
public enum EnumSample {
    MONDAY,
    TUESDAY,
    WEDNESDAY,
    THURSDAY,
    FRIDAY,
    SATURDAY,
    SUNDAY;
}
```

Internally for any constant we define in an enum, a value is assigned starting from 0. So `MONDAY` will have 0, `TUESDAY` 1, and so on. It happens only if we don't define custom values.

```java
public class Main {
    public static void main(String args[]) {
        /* Common functions which are used
           - values()
           - ordinal()
           - valueOf()
           - name()
        */

        // 1. usage of values() and ordinal()
        for (EnumSample sample : EnumSample.values()) {
            System.out.println(sample.ordinal());
        }

        // 2. usage of valueOf() and name()
        EnumSample enumVariable = EnumSample.valueOf("FRIDAY");
        System.out.println(enumVariable.name());
    }
}
// output: 0 1 2 3 4 5 6 (each on its own line) then FRIDAY
```

- `EnumSample.values()` returns an **array of all the constants** present in the enum. Each value that is associated / assigned to the constant is known as its **ordinal**.
- `EnumSample.valueOf("FRIDAY")` iterates over all constants in the enum and returns the constant which matches exactly with the given String (in our case "FRIDAY").
- `.name()` returns the name of the constant.

### 2.2 Enum with custom values

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/12_13_Enum_POJO_Singleton_Immutable_Notes-02.png)

```java
public enum EnumWithCustomValues {
    MONDAY(101, "1st Day Of the Week"),
    TUESDAY(102, "2nd Day Of the Week"),
    WEDNESDAY(103, "3rd Day Of the Week"),
    THURSDAY(104, "4th Day Of the Week"),
    FRIDAY(105, "5th Day Of the Week"),
    SATURDAY(106, "6th Day Of the Week"),
    SUNDAY(107, "7th Day Of the Week");

    private int value;
    private String comment;

    EnumWithCustomValues(int value, String comment) {
        this.value = value;
        this.comment = comment;
    }

    public int getValue() { return value; }
    public void setValue(int value) { this.value = value; }

    public String getComment() { return comment; }
    public void setComment(String comment) { this.comment = comment; }

    public static EnumWithCustomValues getEnumFromValue(int value) {
        for (EnumWithCustomValues enumWithCustomValue : EnumWithCustomValues.values()) {
            if (enumWithCustomValue.value == value) {
                return enumWithCustomValue;
            }
        }
        return null;
    }
}
```

- Each of the variables we define in the enum class will be applicable for every constant in the class. In a way each constant is an **object of the enum class** having the defined variables.
- We also need to define a **parameterised constructor** which will be invoked for every constant.
- To define a method for the whole class (enum) we need to make it **static**, otherwise it will be applicable for all the constants.

```java
public class EnumDemo {
    public static void main(String[] args) {
        EnumWithCustomValues enumWithCustomValue = EnumWithCustomValues.getEnumFromValue(107);
        EnumWithCustomValues enumWithCustomValue1 = EnumWithCustomValues.TUESDAY;
        System.out.println(enumWithCustomValue.getComment());
        System.out.println(enumWithCustomValue1.getComment());
        System.out.println(EnumWithCustomValues.MONDAY.getValue());
        System.out.println(EnumWithCustomValues.MONDAY.getComment());
    }
}
// output:
// 7th Day Of the Week
// 2nd Day Of the Week
// 101
// 1st Day Of the Week
```

### 2.3 Method override by constant

```java
public enum EnumMethodOverrideByConstant {
    MONDAY {
        @Override
        public void dummyMethod() {
            System.out.println("Monday Dummy Method");
        }
    },
    TUESDAY,
    WEDNESDAY,
    THURSDAY,
    FRIDAY,
    SATURDAY,
    SUNDAY;

    public void dummyMethod() {
        System.out.println("Default Dummy Method");
    }
}
```

- Since `dummyMethod` is not static, it is applicable for all constants.
- We can **override the method for a particular constant**.

```java
public class EnumDemo {
    public static void main(String[] args) {
        EnumMethodOverrideByConstant c = EnumMethodOverrideByConstant.MONDAY;
        c.dummyMethod();                                   // Monday Dummy Method
        EnumMethodOverrideByConstant c1 = EnumMethodOverrideByConstant.TUESDAY;
        c1.dummyMethod();                                  // Default Dummy Method
    }
}
```

Since we've overridden `dummyMethod` for `MONDAY`, we got a different output.

### 2.4 Enum with abstract method

```java
public enum EnumWithAbstractMethod {
    MONDAY {
        public void dummyMethod() {
            System.out.println("In Monday Dummy Method");
        }
    },
    TUESDAY {
        public void dummyMethod() {
            System.out.println("In Tuesday Dummy Method");
        }
    },
    WEDNESDAY {
        public void dummyMethod() {
            System.out.println("In Wednesday Dummy Method");
        }
    };

    public abstract void dummyMethod();
}
```

```java
public class EnumDemo {
    public static void main(String[] args) {
        EnumWithAbstractMethod m = EnumWithAbstractMethod.MONDAY;
        m.dummyMethod();                                   // In Monday Dummy Method
        EnumWithAbstractMethod t = EnumWithAbstractMethod.TUESDAY;
        t.dummyMethod();                                   // In Tuesday Dummy Method
    }
}
```

So an enum can have an abstract method which in turn will be **implemented by all the constants**.

### 2.5 Enum implements interface

An enum can also implement an interface.

```java
public interface MyInterface {
    public String toLowerCase();
}

public enum EnumImplementInterface implements MyInterface {
    MONDAY,
    TUESDAY,
    WEDNESDAY,
    THURSDAY,
    FRIDAY,
    SATURDAY,
    SUNDAY;

    @Override
    public String toLowerCase() {
        return this.name().toLowerCase();
    }
}
```

So here the enum implements an interface and we can call `toLowerCase()` for every constant.

```java
public class EnumDemo {
    public static void main(String[] args) {
        EnumImplementInterface a = EnumImplementInterface.MONDAY;
        System.out.println(a.toLowerCase());       // monday
        EnumImplementInterface b = EnumImplementInterface.TUESDAY;
        System.out.println(b.toLowerCase());       // tuesday
    }
}
```

### 2.6 What is the benefit of enum when we can create constants through `static` and `final`?

```java
public class WeekConstants {
    public static final int MONDAY = 0;
    public static final int TUESDAY = 1;
    public static final int WEDNESDAY = 2;
    public static final int THURSDAY = 3;
    public static final int FRIDAY = 4;
    public static final int SATURDAY = 5;
    public static final int SUNDAY = 6;
}

public enum EnumSample {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY;
}
```

```java
public class Main {
    public static void main(String args[]) {
        isWeekend(2);      // wednesday, so it will return false
        isWeekend(6);      // sunday, so it will return true
        isWeekend(100);    // this value is not expected, but still we are able to send this in parameter

        // better readability and full control on what value we can pass in parameter
        isWeekend(EnumSample.WEDNESDAY);    // return false
        isWeekend(EnumSample.SUNDAY);       // return true
    }

    // for the constant class
    public static boolean isWeekend(int day) {
        if (WeekConstants.SATURDAY == day || WeekConstants.SUNDAY == day) {
            return true;
        }
        return false;
    }

    // for the enum
    public static boolean isWeekend(EnumSample day) {
        if (EnumSample.SATURDAY == day || EnumSample.SUNDAY == day) {
            return true;
        }
        return false;
    }
}
```

So as seen in the above example, an enum has the following advantages:
- It has **better readability**.
- We have **control on what value we can pass** in the parameter.

**In simple words:** an enum is a fixed list of named values, and each name is actually an object. You get type safety (nobody can pass `100` as a day) and you can attach data and behaviour to each constant.

# Part C – Final class

## 3. Final class

- It is a class which **cannot be inherited**.

```java
public final class TestClass {
}

public class MyOtherClass extends TestClass {   // compile error: Cannot inherit from final 'TestClass'
}
```

# Part D – Singleton class

## 4. Singleton class

The objective of this class is to **create only a single object**. For example, if we want to create a DB connection, we want it to be singleton.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/12_13_Enum_POJO_Singleton_Immutable_Notes-04.png)

Different ways of creating a singleton class:
- Eager initialization
- Lazy initialization
- Synchronized method / block
- Double check lock (there is a memory issue, resolved through a `volatile` instance variable)
- Bill Pugh solution
- Enum singleton

### 4.1 Eager initialization

```java
public class DBConnection {

    private static DBConnection conObject = new DBConnection();

    private DBConnection() {
    }

    public static DBConnection getInstance() {
        return conObject;
    }
}
```

So we have:
1. Created and initialized the object itself as `private static`, so that it is associated with the class and cannot be accessible outside the class.
2. Created a **private constructor** so that nobody is allowed to create the object of the class using the `new` keyword.
3. Created a **public static method** so that if other classes need the object of this class, they can access it via this method, which returns this same object only.

```java
public class Main {
    public static void main(String args[]) {
        DBConnection connObject = DBConnection.getInstance();
    }
}
```

So this is eager initialization, as we're creating and initialising the object as soon as the program starts, even if it isn't currently used by others.

### 4.2 Lazy initialization

It is created to solve the problem of eager initialization where we're creating and initializing the object as soon as the program starts.

```java
public class DBConnection {

    private static DBConnection conObject;

    private DBConnection() {
    }

    public static DBConnection getInstance() {
        if (conObject == null) {
            conObject = new DBConnection();
        }
        return conObject;
    }
}
```

So in this the object will be created only when someone calls the provided method for the first time. After that, the same object will be returned if someone needs the object and calls the `getInstance` method.

**Disadvantage:** if two threads try to get the object at the same time, the object is null and hence two objects will be created.

**Why two objects? Isn't the same object shared?** Yes, **once the object exists**, every thread gets the same one. The problem happens only on the **very first call**, while `conObject` is still `null`.

`getInstance()` does its job in **two separate steps**:

```java
if (conObject == null) {             // step 1: CHECK
    conObject = new DBConnection();  // step 2: CREATE
}
```

The CPU can pause a thread **between step 1 and step 2** and let another thread run. Here is what can happen:

| Time | Thread T1 | Thread T2 | `conObject` |
|---|---|---|---|
| 1 | checks: is it `null`? → **yes** | | `null` |
| 2 | *(paused before creating)* | checks: is it `null`? → **yes** | still `null` |
| 3 | | creates object **A** | A |
| 4 | continues and creates object **B** (it already passed the check at time 1, so it does not check again) | | B |
| 5 | gets **B** | gets **A** | |

At time 2, T2 sees `null` because T1 hasn't created anything yet. So **both** threads pass the check, and **both** create an object. Now two objects exist and the singleton is broken. (If the constructor opens a database connection, two connections are opened.)

**Proof:** two threads call `getInstance()` at the same time. A short `sleep` in the constructor makes the gap between check and create bigger, so the problem is easy to see:

```java
public class RaceDemo {
    static class DBConnection {
        private static DBConnection conObject;

        private DBConnection() {
            try { Thread.sleep(100); } catch (InterruptedException e) { }   // creating takes some time
        }

        public static DBConnection getInstance() {
            if (conObject == null) {
                conObject = new DBConnection();
            }
            return conObject;
        }
    }

    public static void main(String[] args) throws Exception {
        DBConnection[] got = new DBConnection[2];
        Thread t1 = new Thread(() -> got[0] = DBConnection.getInstance());
        Thread t2 = new Thread(() -> got[1] = DBConnection.getInstance());
        t1.start(); t2.start();
        t1.join();  t2.join();

        System.out.println("T1 got: " + got[0]);
        System.out.println("T2 got: " + got[1]);
        System.out.println("Same object? " + (got[0] == got[1]));
    }
}
```

Output (from a real run):

```
T1 got: RaceDemo$DBConnection@6b95977
T2 got: RaceDemo$DBConnection@8bcc55f
Same object? false
```

Two different hash codes = two different objects.

This kind of bug is called a **race condition** (here, a **check-then-act** race): two threads "race" through the same check before either one finishes. The next two ways fix it:
- **4.3 Synchronized method:** only one thread can be inside `getInstance()` at a time, so check and create happen together.
- **4.4 Double checked locking:** checks again **inside** the lock, so the second thread sees the object is already created and does not create another one.

**In simple words:** after the object is created, all threads share it. But at the very start, two threads can both see "no object yet" before either has made one, so both make one.

### 4.3 Synchronized method

It is used to overcome the problem of lazy initialization where two objects might be created if two threads try to get the object for the first time.

```java
public class DBConnection {

    private static DBConnection conObject;

    private DBConnection() {
    }

    synchronized public static DBConnection getInstance() {
        if (conObject == null) {
            conObject = new DBConnection();
        }
        return conObject;
    }
}
```

The `synchronized` keyword does two things:
- Puts a lock on the method.
- Unlocks the method.

So only one thread is allowed to enter the method at a time. Hence the possibility of 2 objects being created is zero.

The only disadvantage of using synchronized is that it is **very, very slow** and generally not used.

### 4.4 Double checked locking (this is used mostly)

It overcomes the problem in the synchronized method, i.e. slowness.

```java
public class DatabaseConnection {

    private static volatile DatabaseConnection conObject;

    private DatabaseConnection() {
    }

    public static DatabaseConnection getInstance() {
        if (conObject == null) {
            synchronized (DatabaseConnection.class) {
                if (conObject == null) {
                    conObject = new DatabaseConnection();
                }
            }
        }
        return conObject;
    }
}
```

Here the `synchronized` is not on the method, but on the block. Because of `synchronized` on the block, the lock / unlock happens once only (just for the first creation).

**Its disadvantage is that there is a memory issue in this.**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/12_13_Enum_POJO_Singleton_Immutable_Notes-03.png)

Each core has its dedicated L1 cache which is used to cache the objects, and from time to time it syncs with memory.

Say Thread T1's computation is happening at Core 1 and it enters the method to get the object. Since it gets null for the first time, an object will be created and temporarily stored in the cache. At this point Thread T2, whose computation is happening at Core 2, tries to get the object. Now we do have the object created but not yet synced with memory. Hence a second object will be created because the object is not there in memory. Therefore two objects are created despite double checked locking.

**This is solved using the `volatile` keyword.** Volatile means that the object will be created in memory instead of cache, so if we've made any object volatile, any read / write operation happening on it always happens in memory. Since we're using memory and synchronized, this is also a bit slow.

### 4.5 Bill Pugh solution

```java
public class DatabaseConnection {

    private DatabaseConnection() {
    }

    private static class DBConnectionHelper {
        private static final DatabaseConnection INSTANCE_OBJECT = new DatabaseConnection();
    }

    public static DatabaseConnection getInstance() {
        return DBConnectionHelper.INSTANCE_OBJECT;
    }
}
```

The Bill Pugh solution rectified the issue of eager initialization by putting the object inside a **private static nested class**, because this nested class does not get loaded on program startup. Instead it is loaded when it is referred to.

### 4.6 Enum singleton

As we know, in an enum all constructors are private and only one object of an enum is created per JVM. So by default enums are singleton only.

```java
enum DBConnection {
    INSTANCE;
}
```

```java
public class SingletonDemo {
    enum DBConnection {
        INSTANCE;
        public void query(String sql) { System.out.println("Running: " + sql); }
    }

    public static void main(String[] args) {
        DBConnection a = DBConnection.INSTANCE;
        DBConnection b = DBConnection.INSTANCE;
        System.out.println(a == b);       // true
        a.query("select 1");
    }
}
```

**In simple words:** all six ways try to give you exactly one object. Eager builds it at class loading (simple, but built even if unused). Lazy builds it on first use but breaks with two threads. `synchronized` fixes that but locks on every call. Double checked locking locks only on first creation and needs `volatile` so other cores see the object. Bill Pugh gets lazy and thread-safe loading from the class loader. Enum is the shortest and safest.

# Part E – Immutable class

## 5. Immutable class

- We **cannot change the value of an object once it is created**.
- Declare the class as `final` so that it cannot be extended.
- All class members should be `private`, so that direct access can be avoided.
- And class members are initialized only once using the constructor.
- There should **not be any setter methods**, which are generally used to change the value.
- Just getter methods, which **return a copy** of the member variable.
- Examples: `String`, wrapper classes etc.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/12_13_Enum_POJO_Singleton_Immutable_Notes-05.png)

```java
final class MyImmutableClass {

    private final String name;
    private final List<Object> petNameList;

    MyImmutableClass(String name, List<Object> petNameList) {
        this.name = name;
        this.petNameList = petNameList;
    }

    public String getName() {
        return name;
    }

    public List<Object> getPetNameList() {
        // this is required, because making the list final
        // means you cannot now point it to a new list, but you can still add / delete values in it
        // so that's why we send a copy of it.
        return new ArrayList<>(petNameList);
    }
}
```

```java
public class Main {
    public static void main(String args[]) {
        List<Object> petNames = new ArrayList<>();
        petNames.add("sj");
        petNames.add("pj");

        MyImmutableClass obj = new MyImmutableClass("myName", petNames);
        obj.getPetNameList().add("hello");
        System.out.println(obj.getPetNameList());     // [sj, pj]
    }
}
```

Since we're passing a copy of the list, new items won't be added to it, hence making it truly final.

(A fully defensive version also copies the list in the constructor: `this.petNameList = new ArrayList<>(petNameList);`, so the caller's own list cannot change the object's content later either.)

**In simple words:** immutable means "once built, never changes". `final` on a field only stops you from re-pointing it, it does not stop a list from being modified, which is why the getter hands out a copy.

# Part F – Wrapper class

Already discussed in [06 Reference Data Types](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md#5-wrapper-classes).

---

<!-- nav -->
⬅ [10–11 Classes and Generic Classes in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10_11_Classes_and_Generic_Classes_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [14–15 Interfaces in Java – in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/14_15_Interfaces_Notes.md) ➡
<!-- nav -->
