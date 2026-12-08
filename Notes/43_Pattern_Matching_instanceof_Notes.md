# Java 16: Pattern Matching for instanceof (Java #43)

<!-- nav -->
⬅ [42 Java 14: Switch Expression and Enhancements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [44 Java 21: Pattern Matching for Switch](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/44_Pattern_Matching_Switch_Notes.md) ➡
<!-- nav -->

Source: https://1drv.ms/o/c/6b364628c29feb52/IgBJQS9wVkkaRI78ISwP-lLlAfGEeBDYaF6j_APJuTQmUmQ

We have already covered the `instanceof` operator in [20 Operators](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20_Operators_Notes.md).

## 1. The old way

```java
Object obj = "hello world";

if (obj instanceof String) {
    String s = (String) obj;      // type casting
    System.out.println(s.toUpperCase());
}
```

With the old way there is an **extra overhead of doing this type casting**, which is now resolved through the Java 16 pattern matching feature.

## 2. With pattern matching

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/43_Pattern_Matching_instanceof_Notes-01.png)

```java
Object obj = "hello world";

if (obj instanceof String s) {
    // 1. first the comparison happens.
    // 2. if true, then s is automatically type cast and initialized
    System.out.println(s.toUpperCase());
}
```

**In simple words:** `instanceof String s` asks "are you a String?" and, if yes, hands you the same object already cast as `s`. No separate cast line.

## 3. Rules and points

**`s` only exists inside the block.**

```java
if (obj instanceof String s) {
    System.out.println(s.toUpperCase());
}
System.out.println(s);      // invalid, s is not visible here
```

It can further be passed to different methods and is valid as long as it is within its scope.

**The compiler ensures the type safety**, so it works nicely in an if / else-if chain:

```java
if (obj instanceof String s) {
    System.out.println(s.toUpperCase());
}
else if (obj instanceof Integer i) {
    System.out.println(i);
}
else if (obj instanceof User u) {
    System.out.println(u.age());
}
```

**We can combine it with the `&&` operator:**

```java
Object obj = 5;

if (obj instanceof Integer i && i < 10) {
    System.out.println(i);
}
```

**But pattern matching does not work in combination with the `||` operator:**

```java
Object obj = 5;

if (obj instanceof Integer i || obj instanceof String s) {
    System.out.println("obj could be either Integer or String: " + i);
    // i or s is not initialized, because obj could be either Integer or String, there is no guarantee.
}
```

**Pattern matching also works with interfaces.**

```java
public interface Vehicle {
    public void drive();
}

public class TwoWheeler implements Vehicle {
    @Override
    public void drive() {
        System.out.println("Two wheeler drive implementation");
    }
}

public class FourWheeler implements Vehicle {
    @Override
    public void drive() {
        System.out.println("four wheeler drive implementation");
    }
}
```

Without pattern matching:

```java
Object obj = new TwoWheeler();

if (obj instanceof TwoWheeler) {
    TwoWheeler twoWheelerObj = (TwoWheeler) obj;
    twoWheelerObj.drive();
}
else if (obj instanceof FourWheeler) {
    FourWheeler fourWheelerObj = (FourWheeler) obj;
    fourWheelerObj.drive();
}
```

With pattern matching:

```java
Object obj = new TwoWheeler();

if (obj instanceof Vehicle vehicleObj) {
    vehicleObj.drive();
}
```

Output for both: `Two wheeler drive implementation`

## 4. Runnable demo (Java 16 or later)

```java
public class PmDemo {
    record User(int age) { }
    interface Vehicle { void drive(); }
    static class TwoWheeler implements Vehicle { public void drive() { System.out.println("Two wheeler drive implementation"); } }
    static class FourWheeler implements Vehicle { public void drive() { System.out.println("four wheeler drive implementation"); } }

    public static void main(String[] args) {
        Object obj = "hello world";
        if (obj instanceof String) {
            String s = (String) obj;                    // old way: manual cast
            System.out.println(s.toUpperCase());
        }
        if (obj instanceof String s) {                  // Java 16: compare, then cast and initialise
            System.out.println(s.toUpperCase());
        }

        Object[] things = { "hi", 7, new User(30) };
        for (Object o : things) {
            if (o instanceof String s) System.out.println(s.toUpperCase());
            else if (o instanceof Integer i) System.out.println(i);
            else if (o instanceof User u) System.out.println(u.age());
        }

        Object five = 5;
        if (five instanceof Integer i && i < 10) System.out.println(i);     // && works: i is definitely assigned

        // Object x = 5;
        // if (x instanceof Integer i || x instanceof String s) { }         // does not compile: i or s may not be initialised

        Object v = new TwoWheeler();
        if (v instanceof Vehicle vehicleObj) vehicleObj.drive();           // works with interfaces
    }
}
```

Output:

```
HELLO WORLD
HELLO WORLD
HI
7
30
5
Two wheeler drive implementation
```

---

<!-- nav -->
⬅ [42 Java 14: Switch Expression and Enhancements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [44 Java 21: Pattern Matching for Switch](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/44_Pattern_Matching_Switch_Notes.md) ➡
<!-- nav -->
