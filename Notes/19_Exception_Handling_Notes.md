# Exception Handling in Java (Java #19)

<!-- nav -->
⬅ [18 Annotations in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/18_Annotations_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [20 Operators in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20_Operators_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1-J8ppiadzHsgBEJuFOCEVFsOFA5GbeGL/view?usp=drive_link

## 1. What is an exception?

- It's an **event that occurs during the execution of the program**.
- It will **disrupt your program's normal flow**.
- It creates the **Exception object**, which contains information about the error like:
  - Its type of exception and message
  - Stack trace etc.
- The runtime system uses this Exception object and finds the class (method) which can handle it.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/19_Exception_Handling_Notes-01.png)

```java
public class Main {

    public static void main(String[] args) {
        Main sampleObj = new Main();
        sampleObj.method1();
    }

    private void method1() {
        method2();
    }

    private void method2() {
        method3();
    }

    private void method3() {
        int b = 5 / 0;           // exception comes here in method3()
    }
}
```

Output:

```
Exception in thread "main" java.lang.ArithmeticException: / by zero
    at Main.method3(Main.java:18)
    at Main.method2(Main.java:14)
    at Main.method1(Main.java:10)
    at Main.main(Main.java:6)
```

None of the methods handled it, so the runtime system terminated the program abruptly and printed the stack trace.

**In simple words:** when something goes wrong, Java creates an exception object and hands it to the method that is running. If that method does not handle it, it is passed to the caller, then to that caller's caller, all the way up. If nobody handles it, the program stops and prints the path it travelled (the stack trace).

## 2. Exception hierarchy

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/19_Exception_Handling_Notes-02.png)

- `Object` → `Throwable` → `Error` and `Exception`.
- **Error:** serious problems you normally do not handle, e.g. `OutOfMemoryError`, `StackOverflowError`.
- **Exception**
  - **Unchecked / runtime exception:** `ClassCastException`, `ArithmeticException`, `IndexOutOfBoundException` (`ArrayIndexOutOfBoundsException`, `StringIndexOutOfBoundsException`), `NullPointerException`, `IllegalArgumentException` (`NumberFormatException`).
  - **Checked / compile time exception:** `ClassNotFoundException`, `InterruptedException`, `IOException` (`FileNotFoundException`, `EOFException`, `SocketException`), `SQLException`.

Error example:

```java
public class Main {
    public static void main(String[] args) {
        String[] arr = new String[900000000 * 900000000 * 900000000];
    }
}
// Exception in thread "main" java.lang.OutOfMemoryError: Java heap space
```

(In real Java the multiplication above overflows `int`; to really see the error use a big size like `new long[Integer.MAX_VALUE]`.)

## 3. Unchecked / runtime exception

These are the exceptions which **occur during runtime and the compiler does not force us to handle them.**

```java
public class Main {
    public static void main(String[] args) {
        method1();
    }

    public static void method1() {
        throw new ArithmeticException();      // no try/catch or throws needed
    }
}
```

**ClassCastException**

```java
Object val = 0;
System.out.println((String) val);
// Exception in thread "main" java.lang.ClassCastException: java.lang.Integer cannot be cast to java.lang.String
```

**ArithmeticException**

```java
int val = 5 / 0;
// Exception in thread "main" java.lang.ArithmeticException: / by zero
```

**IndexOutOfBoundException** (array)

```java
int[] val = new int[2];
System.out.println(val[3]);
// Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: 3
```

**StringIndexOutOfBoundsException**

```java
String val = "hello";
System.out.println(val.charAt(5));
// Exception in thread "main" java.lang.StringIndexOutOfBoundsException: String index out of range: 5
```

**NullPointerException**

```java
String val = null;
System.out.println(val.charAt(0));
// Exception in thread "main" java.lang.NullPointerException
```

**IllegalArgumentException (NumberFormatException)**

```java
int val = Integer.parseInt("abc");
// Exception in thread "main" java.lang.NumberFormatException: For input string: "abc"
```

## 4. Checked / compile time exception

The **compiler verifies them during the compile time** of the code, and if not handled properly, the **code compilation will fail**.

```java
public class Main {
    public static void main(String[] args) {
        method1();
    }

    public static void method1() {
        throw new ClassNotFoundException();
    }
}
// Main.java:9: error: unreported exception ClassNotFoundException; must be caught or declared to be thrown
```

**Handle it using `throws`:** `throws` tells that this method **MIGHT** throw this exception (or might not), so the caller must handle it appropriately.

```java
public static void method1() throws ClassNotFoundException {
    throw new ClassNotFoundException();
}
// but now main() calling method1() gets the same compile error
```

The caller class needs to then take care:

```java
public class Main {
    public static void main(String[] args) throws ClassNotFoundException {   // passes it on
        method1();
    }

    public static void method1() throws ClassNotFoundException {
        throw new ClassNotFoundException();
    }
}
```

**Handle it using a `try / catch` block:**

```java
public class Main {
    public static void main(String[] args) {
        method1();
    }

    public static void method1() {
        try {
            throw new ClassNotFoundException();
        } catch (ClassNotFoundException exceptionObject) {
            // handle this exception scenario like logging
            exceptionObject.printStackTrace();
        }
    }
}
```

OR handle it in the caller:

```java
public class Main {
    public static void main(String[] args) {
        try {
            method1();
        } catch (ClassNotFoundException exceptionObj) {
            // handle it
        }
    }

    public static void method1() throws ClassNotFoundException {
        throw new ClassNotFoundException();
    }
}
```

## 5. How to handle exceptions: `try`, `catch`, `finally`, `throw`, `throws`

### 5.1 try / catch

- The **try block** specifies the code which can throw an exception.
- A try block is followed either by a **catch block** or a **finally block**.
- The **catch block** is used to catch all the exceptions which can be thrown in the try block.
- **Multiple catch blocks** can be used.

```java
public class Main {
    public static void main(String[] args) {
        try {
            method1("dummy");
        } catch (ClassNotFoundException exceptionObject) {
            // handle it
        } catch (InterruptedException exceptionObject) {
            // handle it
        }
        // catch (FileNotFoundException exceptionObject) { }   // compile error: this exception is never thrown in the try block
    }

    public static void method1(String name) throws ClassNotFoundException, InterruptedException {
        if (name.equals("dummy")) {
            throw new ClassNotFoundException();
        } else if (name.equals("interrupted")) {
            throw new InterruptedException();
        }
    }
}
```

A catch block can **only catch exceptions which can be thrown by the try block**.

**Catch all exception objects** (order matters: specific first, general last):

```java
try {
    method1("dummy");
} catch (ClassNotFoundException exp) {
    // OK: specific first
} catch (Exception exp) {
    // then the general one
}

try {
    method1("dummy");
} catch (Exception exp) {
    //
} catch (ClassNotFoundException exp) {    // compile error: already caught above
    //
}
```

**Catch multiple exceptions in one catch block:**

```java
try {
    method1("dummy");
} catch (ClassNotFoundException | InterruptedException exp) {
    // same handling for both
} catch (Exception exp) {
    // everything else
}
```

### 5.2 try / catch / finally or try / finally

- A finally block can be used **after try or after catch** block.
- The finally block will **always get executed**, even if you just return from the try block or from the catch block.
- At most, we can add only **1 finally block**.
- Mostly used for **closing the object, adding logs** etc.
- If JVM related issues like out of memory, system shut down, or our process is forcefully killed, then the finally block does not get executed.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/19_Exception_Handling_Notes-03.png)

```java
public class Main {
    public static void main(String[] args) {
        try {
            method1("dummy");
        } catch (ClassNotFoundException exp) {
            // handle the exception here.
        } finally {
            // do something there
        }
    }

    public static void method1(String name) throws ClassNotFoundException {
        if (name.equals("dummy")) {
            throw new ClassNotFoundException();
        }
    }
}

// try / finally without catch
public static void main(String[] args) throws ClassNotFoundException {
    try {
        method1("dummy");
    } finally {
        // do something there
    }
}
```

`finally` runs even with `return`:

```java
public class Main {
    public static void main(String[] args) {
        try {
            method1("dummy1");
            return;
        } finally {
            System.out.println("inside finally");
        }
    }

    public static void method1(String name) { }
}
// Output: inside finally
```

### 5.3 throw

- It is used to **throw a new exception** or to **re-throw the exception**.

```java
public class Main {
    public static void main(String[] args) throws ClassNotFoundException {
        try {
            method1();
        } catch (ClassNotFoundException e) {
            throw e;                  // re-throw
        }
    }

    public static void method1() throws ClassNotFoundException {
        throw new ClassNotFoundException();     // throw a new exception
    }
}
```

### 5.4 Creating a custom / user-defined exception class

```java
public class MyCustomException extends Exception {

    MyCustomException(String message) {
        super(message);
    }
}

public class Main {
    public static void main(String[] args) {
        try {
            method1();
        } catch (MyCustomException e) {
            // handle it
        }
    }

    public static void method1() throws MyCustomException {
        throw new MyCustomException("some issue arise");
    }
}
```

(Extend `Exception` for a checked exception, extend `RuntimeException` for an unchecked one.)

### throw vs throws

| `throw` | `throws` |
|---|---|
| A statement that actually throws one exception object | A clause on the method signature that declares which checked exceptions the method might throw |
| `throw new MyCustomException("...")` | `void method1() throws MyCustomException` |

## 6. Why do we need to handle the exception?

- It makes our code **clean** by separating the error handling code from regular code.
- It allows the program to **recover from the error**.
- It allows us to **add more information**, which supports debugging.
- It **improves security**, by hiding the sensitive information.

```java
public void myMethod(int schoolClassNumber) {

    int noOfStudents = getStudentCapacityofClass(schoolClassNumber);
    String[] names = new String[noOfStudents];
    names[0] = "new value";
}
```

**Without exception handling**, we have to do this (notice 2 things: readability and error codes need to be returned):

```java
public int myMethod(int schoolClassNumber) {

    int errorCode = 0;        // 0 means no success

    if (schoolClassNumber > 0 && schoolClassNumber <= 12) {
        int noOfStudents = getStudentCapacityofClass(schoolClassNumber);
        if (noOfStudents != 0) {
            String[] names = new String[noOfStudents];
            if (names != null && names.length > 0) {
                names[0] = "new value";
            } else {
                return -3;
            }
        } else {
            return -2;
        }
    } else {
        errorCode = -1;
    }
    return errorCode;
}
```

**With exception handling:**

```java
public void myMethod(int schoolClassNumber) {

    try {
        int noOfStudents = getStudentCapacityofClass(schoolClassNumber);
        String[] names = new String[noOfStudents];
        names[0] = "new value";
    } catch (IndexOutOfBoundsException expObj) {
        // do something
    } catch (Exception expObj) {
        // do something
    }
}
```

**But remember:** exception handling is a little expensive, especially if the stack trace is huge and it is not handled, or is handled at a parent class.

**Try to avoid using exception handling if you can.** Like in this example, it is not required:

```java
public int myMethod(int a, int b) {
    int val;
    try {
        val = a / b;
    } catch (ArithmeticException exp) {
        val = -1;
    }
    return val;
}

public int myMethod2(int a, int b) {            // better: just check the condition
    if (b == 0) {
        return -1;
    }
    int val = a / b;
    return val;
}
```

A complete runnable example:

```java
public class ExceptionDemo {

    static class MyCustomException extends Exception {
        MyCustomException(String message) { super(message); }
    }

    static void method1(String name) throws MyCustomException {
        if (name.equals("bad")) {
            throw new MyCustomException("some issue arise");
        }
        System.out.println("method1 ok");
    }

    public static void main(String[] args) {
        try {
            method1("good");
            method1("bad");
        } catch (MyCustomException e) {
            System.out.println("caught: " + e.getMessage());
        } finally {
            System.out.println("inside finally");
        }

        try {
            int[] val = new int[2];
            System.out.println(val[3]);
        } catch (ArrayIndexOutOfBoundsException | NullPointerException e) {
            System.out.println("caught runtime exception: " + e.getMessage());
        }
    }
}
```

**In simple words:** checked exceptions are the ones the compiler makes you deal with (catch or declare with `throws`). Unchecked ones are bugs like null or divide-by-zero, the compiler leaves them to you. Use `try` for the risky code, `catch` for the recovery, `finally` for the clean-up that must always happen.

---

<!-- nav -->
⬅ [18 Annotations in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/18_Annotations_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [20 Operators in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20_Operators_Notes.md) ➡
<!-- nav -->
