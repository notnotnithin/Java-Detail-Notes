# Java 16: Records (Java #45)

<!-- nav -->
⬅ [44 Java 21: Pattern Matching for Switch](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/44_Pattern_Matching_Switch_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [46 Java 15: Text Blocks](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/46_Text_Blocks_Notes.md) ➡
<!-- nav -->

Source: https://1drv.ms/o/c/6b364628c29feb52/IgBJQS9wVkkaRI78ISwP-lLlAfGEeBDYaF6j_APJuTQmUmQ

## 1. The problem first

To create an **immutable class which is required as simply a data carrier (like a POJO)**, we need to write the code below:

```java
public final class User {

    private final String name;
    private final int age;

    public User(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public String getName() { return name; }

    public int getAge() { return age; }

    @Override
    public boolean equals(Object o) { /* equals logic here */ }

    @Override
    public int hashCode() { /* hashCode logic here */ }

    @Override
    public String toString() { /* toString logic here */ }
}

User userObj1 = new User("name1", 28);
userObj1.getName();
userObj1.getAge();
```

One thing we can easily notice is: **lots of boilerplate code (just for a basic immutable POJO class).** That is where **Java 16 Records** come into the picture.

**But wait:** Lombok already reduces some of it ([39 Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md)): `@Getter` and `@Setter`, `@EqualsAndHashCode`, `@AllArgsConstructor`, `@ToString`, and `@Value` for an immutable class. **Then why do we need a record?** The answer comes at the end of this note, after we understand how records work.

## 2. Records

- They help us to create an **immutable class in a short way.**
- Mostly designed to **reduce boilerplate code for data carrying classes** (like a POJO).

**Syntax:** `record YourRecordName(Type field1, Type field2, ...) { }`

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/45_Records_Notes-01.png)

```java
// User.java
public record User(String name, int age) { }
```

After `javac User.java`, `User.class` looks like this:

```java
public record User(String name, int age) {
    public User(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public String name() {
        return this.name;
    }

    public int age() {
        return this.age;
    }
}
```

```java
User obj1 = new User("myName", 28);
System.out.println("name: " + obj1.name() + ", age: " + obj1.age());
System.out.println(obj1.toString());
```

Output:

```
name: myName, age: 28
User[name=myName, age=28]
```

## 3. Rules of records

- The `record` keyword is equivalent to a **`final class`**.
- Record access specifier rules are similar to a normal class.
- Every record **by default extends `java.lang.Record`** implicitly. Why? Because the Java framework can identify that `User` is a record or not via its superclass only: `getSuperclass() == java.lang.Record.class`.
- That is why **`extends` is not allowed on a record** (we know that in Java we cannot extend more than 1 class, multiple inheritance is not supported).

```java
public record User(String name, int age) extends MyService { }    // 'extends' not allowed on record
```

- But we **can implement more than one interface**, like any other normal class:

```java
public record User(String name, int age) implements Comparable<User> {

    @Override
    public int compareTo(User other) {
        return this.age - other.age;
    }
}
```

### Record components

- `record User(String name, int age)` generates **`private final` fields**, generally called **"record components"**.
- **We cannot add more instance fields.** All instance fields must be defined in the record header only. That is why it is sometimes called a **"transparent data carrier"**: just by seeing the record header we can tell what this record is carrying.

```java
public record User(String name, int age) {
    String lastName;        // error: not allowed
}
```

- **Static fields are allowed**, as they do not belong to an individual instance. So each `User` object is still immutable.

```java
public record User(String name, int age) {
    public static String lastName;
}
```

### Canonical constructor

- A **canonical constructor** (a constructor that takes all record components in order) is generated automatically.
- We can **override** the canonical constructor if we want:

```java
public record User(String name, int age) {
    public User(String name, int age) {
        if (age < 0) throw new IllegalArgumentException("Age must be positive");
        this.name = name;
        this.age = age;
    }
}
```

- We can have a **compact constructor**, a shorthand form of the canonical constructor. The compiler implicitly assumes the parameters are the record components in the declared order:

```java
public record User(String name, int age) {

    public User {
        if (age < 0) throw new IllegalArgumentException("Age must be positive");

        // compiler does "this.name = name;" and "this.age = age;" automatically
    }
}
```

- We can have **more constructors with different parameter lists**, but directly or indirectly they must **delegate the call to the canonical constructor**. Why? The canonical constructor guarantees that all fields (components) get initialized. If this were not mandatory, some field might stay uninitialized.

```java
public record User(String name, int age) {

    public User(int age) {
        this("defaultName", age);
    }
}
```

- By default, the implicit declaration of the canonical constructor has the **same accessibility as the record class**. If we override it, we **cannot restrict the access level**.
  - `public record` → `public` canonical constructor:

```java
public record User(String name, int age) {
    // Canonical constructor must be public (because the record is public)
    public User(String name, int age) {
        this.name = name;
        this.age = age;
    }
}
```

  - A non-public canonical constructor on a public record is an error: *Canonical constructor access level cannot be more restrictive than the record access level ('public')*.
  - A record at package level: either a package-level or a public canonical constructor are both allowed:

```java
record User(String name, int age) {          // package-private record
    User(String name, int age) { ... }       // package-private constructor: fine
}
record User(String name, int age) {
    public User(String name, int age) { ... }   // public constructor: fine
}
```

### Defensive copying

```java
public record User(String name, List<String> hobbies) { }
```

Even though the `hobbies` **reference** is immutable, the **list it points to** is not.

```java
List<String> hobbies = new ArrayList<>();
hobbies.add("A");
hobbies.add("B");

User obj1 = new User("myName", hobbies);
obj1.hobbies().add("C");

System.out.println(obj1.hobbies());      // [A, B, C]
```

So always make sure of doing **defensive copying**:

```java
public record User(String name, List<String> hobbies) {

    public User {
        hobbies = List.copyOf(hobbies);
    }
}
```

`copyOf` internally creates an **unmodifiable** list (`ImmutableCollections.listCopy(coll)`). If we now try to update it:

```java
obj1.hobbies().add("C");
// Exception in thread "main" java.lang.UnsupportedOperationException
```

### Accessor methods

- For every record component (field) a **public accessor method** is generated automatically.
- They are **named exactly as the component** (`name()`, `age()`, not `getName()`).
- **No setter method** is created.
- We can **override** these accessor methods:

```java
public record User(String name, int age) {

    @Override
    public int age() {
        // custom logic here
        return age;
    }
}
```

- We can **add more methods** if required.
- The `equals`, `hashCode` and `toString` code is **generated at runtime when the class is loaded**. But we can override them if required:

```java
@Override public boolean equals(Object o) { ... }
@Override public int hashCode() { ... }
@Override public String toString() { ... }
```

## 4. Nested records

Nested records are very much similar to nested classes ([10–11 Classes and Generic Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10_11_Classes_and_Generic_Classes_Notes.md)) but with **1 minor change**.

- In records we can also create nested records, which can be `private` / `protected` / `public` like nested classes.
- The only difference: in a record, **only static nested records are possible**, and non-static nested records are not possible.

```java
public record User(String name, int age) {

    record NestedAddressRecord() {        // static by default
        public void display() {
            System.out.println("hello inside nested static record");
        }
    }
}

User.NestedAddressRecord addressObj = new User.NestedAddressRecord();
addressObj.display();
```

One more example, putting a nested record, a static nested class and a non-static nested class together:

```java
public record User(String name, int age) {

    record NestedAddressRecord() {
        public void display() {
            // we can only access static data of the parent User, but cannot access non-static fields like name and age.
            System.out.println("hello inside nested static record");
        }
    }

    static class NestedAddressStaticClass {
        public void display() {
            System.out.println("hello inside static nested class");
        }
    }

    class NestedAddressNonStaticClass {
        public void display() {
            System.out.println("hello inside non-static nested class and can access parent non static fields " + name);
        }
    }
}

User.NestedAddressRecord addressRecordObj = new User.NestedAddressRecord();
addressRecordObj.display();

User.NestedAddressStaticClass nestedAddressStaticClassObj = new User.NestedAddressStaticClass();
nestedAddressStaticClassObj.display();

User userObj = new User("myName", 28);
User.NestedAddressNonStaticClass nestedAddressNonStaticClassObj = userObj.new NestedAddressNonStaticClass();
nestedAddressNonStaticClassObj.display();
```

Output:

```
hello inside nested static record
hello inside static nested class
hello inside non-static nested class and can access parent non static fields myName
```

### Why only static nested records are allowed?

A record is a **transparent data carrier**: all its fields must be defined in the record header.

```java
record User(String a) {
    record Address(String b) { }     // say hypothetically it is non-static
}
```

If the nested record were non-static it could access the parent's fields, so internally `Address` would contain a reference to `User`:

```java
private final User userObj;     // hidden reference
```

This **violates the promise** of records: the state of the nested record `Address` is **not fully declared** in `record Address(String b)`, it carries extra, invisible state (`userObj`). That breaks the **transparency** principle.

## 5. Local records

Similar to local classes, we can also create **local records**: records within a block like a method block, while loop block, if condition block etc.

- Its access modifier is similar to local classes, i.e. a local record **cannot be declared public/private/protected**. Why? Because the local record's scope is limited to the block, so giving an access modifier does not make any sense.
- A local record cannot be instantiated outside of the block.
- There are **no static local records**, because static means something belongs to the class, but a local record's scope is a block, not a class.

```java
public record User(String name, int age) {

    public void printAddress(String city, String country) {

        // Define a local record only for this method
        record Address(String city, String country) {

            public String fullAddress() {
                return city + ", " + country;
            }
        }

        Address address = new Address(city, country);
        System.out.println(name + " (" + age + ") lives at " + address.fullAddress());
    }
}

User userObj = new User("myName", 27);
userObj.printAddress("cityName", "stateName");
```

Output: `myName (27) lives at cityName, stateName`

## 6. Then why do we need a record when Lombok exists?

- Lombok is a **third party library** that generates code during compilation, and needs the jar and the IDE plugin ([39 Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md)). A record is **part of the language itself**, with no library and no setup.
- A record is a **transparent data carrier** by design: the header is the complete description of the state, and it is always immutable. A Lombok class can still hold extra fields, setters or mutable state.
- Records are understood by the language features around them: **pattern matching** (`instanceof` and `switch`, see [43](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md) and [44](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/44_Pattern_Matching_Switch_Notes.md)), sealed hierarchies ([41](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md)) and serialization.

## 7. Runnable demo (Java 16 or later)

```java
import java.util.*;

public class RecDemo {
    record User(String name, int age) { }

    record Person(String name, int age) {
        Person {                                             // compact canonical constructor
            if (age < 0) throw new IllegalArgumentException("Age must be positive");
        }
        Person(int age) { this("defaultName", age); }        // other constructors delegate to the canonical one
    }

    record Sorted(String name, int age) implements Comparable<Sorted> {
        @Override public int compareTo(Sorted other) { return this.age - other.age; }
    }

    record Shape(String name, List<String> hobbies) {
        Shape { hobbies = List.copyOf(hobbies); }            // defensive copy
    }

    record Counter(String name) {
        static int created = 0;                              // static fields are allowed
        record NestedAddressRecord() { void display() { System.out.println("hello inside nested static record"); } }
        Counter { created++; }
    }

    record Greeter(String name, int age) {
        @Override public int age() { return age; }          // we can override accessors
        void printAddress(String city, String country) {
            record Address(String city, String country) {   // local record
                String fullAddress() { return city + ", " + country; }
            }
            System.out.println(name + " (" + age + ") lives at " + new Address(city, country).fullAddress());
        }
    }

    public static void main(String[] args) {
        User obj1 = new User("myName", 28);
        System.out.println("name: " + obj1.name() + ", age: " + obj1.age());
        System.out.println(obj1);                                         // User[name=myName, age=28]
        System.out.println(obj1.equals(new User("myName", 28)) + " " + (obj1.hashCode() == new User("myName", 28).hashCode()));
        System.out.println(User.class.getSuperclass() == java.lang.Record.class);   // true
        System.out.println(java.lang.reflect.Modifier.isFinal(User.class.getModifiers()));  // true

        try { new Person("x", -1); } catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }
        System.out.println(new Person(10));

        List<Sorted> l = new ArrayList<>(List.of(new Sorted("a", 30), new Sorted("b", 20)));
        Collections.sort(l);
        System.out.println(l);

        List<String> hobbies = new ArrayList<>(List.of("A", "B"));
        Shape s = new Shape("myName", hobbies);
        hobbies.add("C");                                                  // does not affect the record
        System.out.println(s.hobbies());
        try { s.hobbies().add("C"); } catch (UnsupportedOperationException e) { System.out.println("UnsupportedOperationException"); }

        new Counter("x"); new Counter("y");
        System.out.println(Counter.created);
        new Counter.NestedAddressRecord().display();

        new Greeter("myName", 27).printAddress("cityName", "stateName");
    }
}
```

Output:

```
name: myName, age: 28
User[name=myName, age=28]
true true
true
true
Age must be positive
Person[name=defaultName, age=10]
[Sorted[name=b, age=20], Sorted[name=a, age=30]]
[A, B]
UnsupportedOperationException
2
hello inside nested static record
myName (27) lives at cityName, stateName
```

**In simple words:** a `record` is a short way to say "this class only carries these values". You list the values once in the header and Java gives you the final class, the private final fields, the constructor, the accessors and `equals`/`hashCode`/`toString`. Validate in a compact constructor, copy mutable inputs defensively, and keep in mind it can never have extra instance fields, setters or a parent class.

---

<!-- nav -->
⬅ [44 Java 21: Pattern Matching for Switch](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/44_Pattern_Matching_Switch_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [46 Java 15: Text Blocks](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/46_Text_Blocks_Notes.md) ➡
<!-- nav -->
