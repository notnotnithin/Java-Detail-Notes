# Java Variables – Reference (Non-Primitive) Data Types in Depth (Java #6)

<!-- nav -->
⬅ [04–05 Java Variables – Primitive Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/04_05_Primitive_Data_Types_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [07–08 Methods and Constructors in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/07_08_Methods_and_Constructors_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1y23GVqAKPxQ72ZAP1_uOsJW2XfnBDhX5/view?usp=drive_link

## 1. Reference data types

There are mainly 4 types of reference data types:
- Class
- String
- Interface
- Array

### What is a reference?

Take a class `Employee`:

```java
public class Employee {
    int empId;

    public int getEmpId() {
        return empId;
    }

    public void setEmpId(int empId) {
        this.empId = empId;
    }
}
```

Now create an object of class `Employee`:

```java
public class Student {
    public static void main(String[] args) {
        Employee empObject = new Employee();
    }
}
```

The `new` keyword allocates a memory block (the object) and the variable's name holds a **reference** to the actual memory.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/06_Reference_Data_Types_Notes-01.png)

In Java, **everything is pass by value**. With the help of reference variables we achieve the functionality of pointers in C++ (what is copied is the reference value).

**What "pass by value" means:** when you call a method, Java **copies** each argument and gives the method the **copy**, never the caller's variable itself. What gets copied depends on what the variable holds:

- **Primitive variable** (`int`, `double`, `boolean`, …): it holds the value itself, so the **value** is copied. The method can change its copy, but the caller's variable stays the same.
- **Reference variable** (objects, arrays, `String`, …): it holds a **reference** (the address of the object on the heap), so the **reference** is copied. Now the caller's variable and the method's parameter are two references pointing to the **same object**:
  - Changing the **object** through the copy (`e.empId = 99`) **is visible** to the caller, because there is only one object.
  - Re-pointing the **copy** to a new object (`e = new Employee()`) **is not visible** to the caller, because only the method's copy of the reference changes.

So Java has **no pass by reference** (like C++'s `int &x`): a method can never make the caller's variable point to a different object. Reference variables give us pointer-like behaviour, but without pointer arithmetic.

```java
static void addOne(int x) {
    x = x + 1;                   // changes only the copy
}

int n = 5;
addOne(n);
System.out.println(n);           // 5 (the primitive value was copied)
```

```java
public class PassByValueDemo {
    static class Employee { int empId; }

    static void change(Employee e) {
        e.empId = 99;            // follows the copied reference, changes the real object
        e = new Employee();      // only changes the local copy of the reference
        e.empId = 1;
    }

    public static void main(String[] args) {
        Employee emp = new Employee();
        emp.empId = 10;
        change(emp);
        System.out.println(emp.empId);   // 99
    }
}
```

**In simple words:** a normal variable holds the value itself. A reference variable holds only the address of an object that lives on the heap. Java copies that address when you pass it to a method, so the method can change the object but cannot re-point your variable.

## 2. String

- Strings are **immutable** in Java.
- A `String` holds a string literal.
- Inside the heap there is a fixed memory space known as the **String Constant Pool**. The String variable holds a reference to the corresponding string literal in the String Constant Pool.

```java
String s1 = "hello";
String s2 = "hello";
```

Since strings are immutable, 2 same strings hold a reference to the **same string literal** in the String Constant Pool. So both `s1` and `s2` hold a reference to the same literal `"hello"`.

This applies to normal strings. If we create one using the `new` keyword, it is stored as a normal object in the heap:

```java
String s3 = new String("hello");
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/06_Reference_Data_Types_Notes-02.png)

```java
public class StringPoolDemo {
    public static void main(String[] args) {
        String s1 = "hello";
        String s2 = "hello";
        String s3 = new String("hello");

        System.out.println(s1 == s2);          // true  (same object in the pool)
        System.out.println(s1 == s3);          // false (s3 is a separate heap object)
        System.out.println(s1.equals(s3));     // true  (same characters)
        System.out.println(s1 == s3.intern()); // true  (intern() returns the pooled literal)
    }
}
```

**In simple words:** `==` compares addresses, `equals()` compares text. Two literals with the same text share one pooled object, but `new String(...)` always makes a fresh one.

## 3. Interface

Create an interface and implement it:

```java
public interface Person {
    public String profession();
}

public class Teacher implements Person {
    @Override
    public String profession() {
        return "teaching";
    }
}

public class Engineer implements Person {
    @Override
    public String profession() {
        return "software engineer";
    }
}
```

Now create a few objects in a class:

```java
public class Student {
    public static void main(String[] args) {
        Person softwareEngineer = new Engineer();
        Person teacher = new Teacher();
        Teacher teacher1 = new Teacher();
        Engineer softwareEngineer1 = new Engineer();
    }
}
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/06_Reference_Data_Types_Notes-03.png)

The variables `softwareEngineer` and `teacher` hold a reference to `Engineer` and `Teacher` type objects in the heap memory. So we can store the objects of a child in a parent-type variable, or store the objects in the same class itself, but **we cannot create an object of an interface**:

```java
Person person = new Person();   // This is wrong: Person is abstract, cannot be instantiated
```

```java
// Runnable demo (types shown in one file; the interface and classes are package-private here)
interface Person { String profession(); }
class Teacher implements Person { public String profession() { return "teaching"; } }
class Engineer implements Person { public String profession() { return "software engineer"; } }

public class InterfaceRefDemo {
    public static void main(String[] args) {
        Person softwareEngineer = new Engineer();
        Person teacher = new Teacher();
        System.out.println(softwareEngineer.profession());   // software engineer
        System.out.println(teacher.profession());            // teaching
    }
}
```

**In simple words:** an interface is a contract, not a thing you can build. But a variable of the interface type can point to any object whose class signs that contract.

## 4. Array

- A sequence of memory storing the **same datatype**.
- `int[] arr = new int[5];` or `int arr[] = new int[5];` (5 is the capacity of the array).

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/06_Reference_Data_Types_Notes-04.png)

`arr[0] = 10, arr[1] = 6, arr[2] = 10, arr[3] = 40, arr[4] = 20`

Arrays can be assigned in multiple ways and can be of multiple types like 1D, 2D etc.

```java
public class ArrayDemo {
    public static void main(String[] args) {
        int[] arr = new int[5];            // all elements start as 0
        arr[0] = 10; arr[1] = 6; arr[2] = 10; arr[3] = 40; arr[4] = 20;

        int[] other = {10, 6, 10, 40, 20};         // another way to assign
        int[][] grid = {{1, 2, 3}, {4, 5, 6}};     // 2D array

        System.out.println(arr.length);            // 5
        System.out.println(grid[1][2]);            // 6
        System.out.println(java.util.Arrays.toString(other));
    }
}
```

## 5. Wrapper classes

For each primitive data type there is a corresponding reference type known as a **wrapper class**.

| Primitive | Wrapper |
|---|---|
| `int` | `Integer` |
| `char` | `Character` |
| `short` | `Short` |
| `byte` | `Byte` |
| `long` | `Long` |
| `float` | `Float` |
| `double` | `Double` |
| `boolean` | `Boolean` |

### Why do we need wrapper classes?
- We get the advantages of passing by reference. For example, if we declare a wrapper type of `int`, i.e. `Integer`, we can handle it as an object. Primitives are stored on the stack (as local variables) and not as heap objects, so they cannot be treated as objects.
- **Collections work on objects only**, i.e. on reference data types, so we need wrapper classes to use collections.

```java
import java.util.ArrayList;
import java.util.List;

List<Integer> list = new ArrayList<>();   // List<int> is not allowed
list.add(10);                              // int -> Integer (autoboxing)
int first = list.get(0);                   // Integer -> int (unboxing)
```

### Autoboxing
To convert a primitive data type to its wrapper.

```java
int a = 10;
Integer a1 = a;     // primitive to its wrapper
```

### Unboxing
To convert a wrapper class to a primitive.

```java
Integer x = 20;
int x1 = x;         // wrapper to primitive
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/06_Reference_Data_Types_Notes-05.png)

**In simple words:** wrapper classes are the object versions of primitives. Java converts between the two automatically (boxing and unboxing), so you can put numbers in lists and maps.

## 6. Constant variable

- We cannot change the value of a constant variable. It is usually created using the **`final`** keyword.

```java
static final int VAR = 10;
```

- `static` means only **one copy** exists.
- `final` means the value of `VAR` **can't be changed**.

```java
public class ConstantDemo {
    static final int VAR = 10;

    public static void main(String[] args) {
        System.out.println(VAR);
        // VAR = 20;   // compile error: cannot assign a value to final variable VAR
    }
}
```

---

<!-- nav -->
⬅ [04–05 Java Variables – Primitive Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/04_05_Primitive_Data_Types_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [07–08 Methods and Constructors in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/07_08_Methods_and_Constructors_Notes.md) ➡
<!-- nav -->
