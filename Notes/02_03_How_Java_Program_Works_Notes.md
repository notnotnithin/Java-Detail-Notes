# How a Java Program Works (Java #2, #3)

<!-- nav -->
⬅ [01 OOPs Concepts in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/01_OOPs_Concepts_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [04–05 Java Variables – Primitive Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/04_05_Primitive_Data_Types_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1orNECv5ucicgyhcC58tsQ10lTqj0Xc0K/view?usp=drive_link

## 1. What is Java?

- A **platform independent** language.
- Supports **OOPs**.
- **Portability – WORA:** Write Once, Run Anywhere.

## 2. The 3 main components: JVM, JRE and JDK

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/02_03_How_Java_Program_Works_Notes-01.png)

**In simple words:** the three are nested like Russian dolls. JVM is the innermost, JRE wraps the JVM, and JDK wraps the JRE.

### 2.1 JVM – Java Virtual Machine

- It is just an **abstract machine that doesn't exist physically**.
- Flow: Java program → (compiler) → **bytecode** → (JVM) → **machine code** → (CPU) → output.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/02_03_How_Java_Program_Works_Notes-02.png)

- The JVM is **platform dependent**. We need to install a JVM based on the platform, i.e. macOS, Linux or Windows.
- **Input for the JVM is bytecode and output is machine code.**
- Since bytecode can be run by **any** JVM, it makes a Java program **platform independent**.
- The JVM has a **JIT (Just In Time) compiler** which takes bytecode and converts it into machine code. It does not do this for the whole program up front: it compiles only the code that runs often (see 2.2).

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/02_03_How_Java_Program_Works_Notes-03.png)

```java
// Hello.java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, Java");
    }
}
```

```
javac Hello.java      # compiler produces Hello.class (bytecode)
java Hello            # JVM loads Hello.class and runs it
javap -c Hello        # optional: shows the bytecode instructions
```

**In simple words:** `javac` does not produce machine code, it produces bytecode, a neutral format. Every operating system has its own JVM that knows how to turn that bytecode into instructions for its own CPU. So the same `.class` file runs everywhere (WORA), but the JVM itself has to be the right one for your machine.

### 2.2 What happens when you run `java Hello`

The JVM is **not** a background service that keeps running and waits for `.class` files. **Every time you run a Java program, a new JVM is started as its own OS process, runs the program, and exits when it is done.**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/02_03_How_Java_Program_Works_Notes-05.png)

#### Step 1: the launcher starts the JVM

- `java` is an ordinary **native program** (`java` on macOS/Linux, `java.exe` on Windows), called the **Java launcher**.
- The OS starts it as a **new process**. The launcher then loads the JVM itself, a native library (`libjvm.dylib` / `libjvm.so` / `jvm.dll`), into that process.
- The JVM sets up its runtime: **heap**, **threads**, **garbage collector** and **class loaders**.
- The launcher finds the main class and calls `public static void main(String[] args)` on the **main thread**.
- The IDE's Run button, `mvn exec`, `java -jar app.jar` and a Docker container's entrypoint all run `java ...` under the hood. Running a program twice gives **two separate JVMs**, each with its own heap.

#### Step 2: class loading (lazy)

Classes are loaded **only when they are first needed**, not all at start-up. Each class goes through three phases:

- **Loading:** a **class loader** finds the `.class` file and reads its bytecode. Java's own classes come from the **bootstrap** and **platform** class loaders, your classes from the **application** class loader (which searches the **classpath**).
- **Linking:**
  - **Verification:** the bytecode is checked to be valid and safe.
  - **Preparation:** memory is allocated for static fields and they get default values (`0`, `false`, `null`).
  - **Resolution:** symbolic references (names of classes, methods, fields) are replaced with direct references.
- **Initialization:** static initializers and `static { }` blocks run, and static fields get their real values.

#### Step 3: execution engine (interpret first, JIT-compile hot code)

The JVM does **not** compile the whole `.class` file into machine code before running it:

- **Interpreter:** the JVM starts by **interpreting** the bytecode, reading one instruction at a time and carrying it out. The interpreter is itself native machine code, so the program starts running immediately.
- **Profiling:** while interpreting, the JVM counts how often each method and loop runs.
- **JIT compiler:** when a method becomes **hot** (runs often), the **JIT (Just In Time) compiler** compiles it into **native machine code**. HotSpot, the standard JVM, has two: **C1** (compiles fast, light optimisation) and **C2** (compiles slower, heavy optimisation). This is called **tiered compilation**.
- **Code cache:** compiled machine code is stored in the **code cache**, and later calls jump straight to it instead of being interpreted.
- Code that runs rarely may **never** be compiled.

So the CPU never runs bytecode directly. It runs either the **interpreter's** machine code (which is working through your bytecode) or the **JIT-compiled** machine code.

#### Step 4: the JVM shuts down

- The JVM exits when `main` has returned **and** no **non-daemon** threads are still running, or when `System.exit()` is called. The process ends with it.
- JIT-compiled code lives only in that process's memory, so the next `java Hello` starts **warming up** from scratch. That is why a Java program is a little slower in its first seconds.
- Newer options reduce this: **Class Data Sharing (CDS)** and the **AOT cache** reuse some loading and linking work from earlier runs, and **GraalVM `native-image`** compiles the whole program **ahead of time (AOT)** into a standalone executable with no JIT.

```
java Hello
  → OS starts a new process; the launcher loads the JVM into it
  → class loader: load Hello.class → link (verify, prepare, resolve) → initialize
  → main() runs on the main thread:
        interpreter executes the bytecode
        hot methods → JIT (C1 / C2) → native machine code in the code cache → CPU
  → main ends and no non-daemon threads are left → JVM shuts down → process exits
```

**In simple words:** typing `java Hello` starts a brand-new JVM just for that run. It loads classes only when they are needed, starts by interpreting the bytecode so the program begins straight away, and quietly compiles the busiest parts into real machine code so they run fast. When the program finishes, that JVM and everything it compiled are gone.

### 2.3 JRE – Java Runtime Environment

- JRE contains the **JVM and the class libraries**, i.e. the libraries which we have used in the code.
- If we have the JRE, we can **run** any Java program, but we **cannot code** the program.

### 2.4 JDK – Java Development Kit

- It has the programming language information.
- It has the **compiler (`javac`)**.
- It has the **debugger**.
- So **JDK = JRE + (programming language + compiler + debugger + other development components)**.

**All three are platform dependent, but the compiled bytecode is platform independent.**

**In simple words:** to only run a Java program you need the JRE. To write and compile one you need the JDK.

## 3. Editions of Java

- **JSE** – Java Standard Edition
- **JEE** – Java Enterprise Edition (Jakarta EE)
- **JME** – Java Micro / Mobile Edition

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/02_03_How_Java_Program_Works_Notes-04.png)

- **JSE is the core Java.**
- **JEE = JSE + Servlets + JSP + Transaction API + Persistence API**
- **JME = API for mobile applications**

## 4. Why only one public class in a file?

A source file can hold many classes, but at most **one public class**, and the file must be named exactly after it. The reason is that the compiler and the JVM find a public class by file name: if `Hello` is public, it must live in `Hello.java`, so two public classes would need two file names in one file.

```java
// File: Hello.java
public class Hello {           // OK: public class matches the file name
    public static void main(String[] args) {
        new Helper().help();
    }
}

class Helper {                 // OK: non-public (package-private) classes can share the file
    void help() { System.out.println("helping"); }
}

// public class Other { }      // compile error: class Other is public, should be declared in a file named Other.java
```

**In simple words:** one public class per file, and the file name is the class name. Other helper classes can sit in the same file as long as they are not public.

---

<!-- nav -->
⬅ [01 OOPs Concepts in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/01_OOPs_Concepts_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [04–05 Java Variables – Primitive Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/04_05_Primitive_Data_Types_Notes.md) ➡
<!-- nav -->
