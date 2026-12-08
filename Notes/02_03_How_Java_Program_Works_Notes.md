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
- The JVM has a **JIT (Just In Time) compiler** which takes bytecode and converts it into machine code.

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

### 2.2 JRE – Java Runtime Environment

- JRE contains the **JVM and the class libraries**, i.e. the libraries which we have used in the code.
- If we have the JRE, we can **run** any Java program, but we **cannot code** the program.

### 2.3 JDK – Java Development Kit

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
