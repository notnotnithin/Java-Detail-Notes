# Annotations in Java (Java #18)

<!-- nav -->
⬅ [17 Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17_Java_Reflection_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [19 Exception Handling in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/19_Exception_Handling_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1zlZFUnNwuksAUJKwRXiIHkx2_8YrDWgb/view?usp=drive_link

## 1. What is an annotation?

- It is kind of adding **META DATA** to the Java code.
- Its usage is **OPTIONAL**.
- We can use this meta data information at **runtime** and can add certain logic in our code if wanted.
- How to read the meta data information? Using **reflection** (see [17 Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17_Java_Reflection_Notes.md)).
- Annotations can be applied anywhere: classes, methods, interfaces, fields, parameters etc.

Example: an annotation is denoted using `@`.

```java
public interface Bird {
    public boolean fly();
}

public class Eagle implements Bird {

    @Override                      // annotation
    public boolean fly() {
        return true;
    }
}
```

**In simple words:** an annotation is a sticky note you attach to a class, method or field. By itself it does nothing. The compiler, a tool or a framework reads the note and acts on it.

## 2. Types of annotations

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/18_Annotations_Notes-01.png)

- **Pre-defined annotations**
  - Used on Java code (like classes, methods etc.): `@Deprecated`, `@Override`, `@SuppressWarnings`, `@FunctionalInterface`, `@SafeVarargs`
  - Used on annotations (called **meta-annotations**): `@Target`, `@Retention`, `@Documented`, `@Inherited`, `@Repeatable` (Java 8 feature)
- **Custom annotations / user defined:** `@{our custom name}`

## 3. Annotations used on Java code

### 3.1 `@Deprecated`

- Usage of a deprecated class, method or field shows you a compile time **WARNING**.
- Deprecation means no further improvement is happening on this, and you should use a new alternative method or field instead.
- Can be used over: Constructor, Field, Local Variable, Method, Package, Parameter, Type (class, interface, enum).

```java
public class Mobile {

    @Deprecated
    public void dummyMethod() {
        // do something
    }
}

public class Main {
    public static void main(String args[]) {
        Mobile mobileObj = new Mobile();
        mobileObj.dummyMethod();       // compile time warning: 'dummyMethod()' is deprecated
    }
}
```

### 3.2 `@Override`

- During compile time, it will check that the method really **overrides** a parent method.
- It throws a compile time error if it does not match with the parent method.
- Can be used over: **METHODS**.

```java
public interface Bird {
    public boolean fly();
}

public class Eagle implements Bird {

    @Override
    public boolean fly1() {            // compile error: method does not override or implement a method from a supertype
        return true;
    }
}
```

### 3.3 `@SuppressWarnings`

- It will tell the compiler to **IGNORE** any compile time **WARNING**.
- Use it safely: it could lead to a **runtime exception** if any valid warning is IGNORED.
- Can be used over: Field, Method, Parameter, Constructor, Local Variable, Type (class, interface or enum).

```java
public class Main {

    @SuppressWarnings("deprecation")          // on the method
    public static void main(String args[]) {
        Mobile mobileObj = new Mobile();
        mobileObj.dummyMethod();
    }
}

// OR on the class
@SuppressWarnings("deprecation")
public class Main {
    public static void main(String args[]) {
        Mobile mobileObj = new Mobile();
        mobileObj.dummyMethod();
    }
}

// OR suppress everything
public class Main {

    @SuppressWarnings("all")
    public static void main(String args[]) {
        Mobile mobileObj = new Mobile();
        mobileObj.dummyMethod();
    }
}

// another example: an unused method
public class Main2 {
    public static void main(String args[]) { }

    @SuppressWarnings("unused")
    public void unusedMethod() { }
}
```

### 3.4 `@FunctionalInterface`

- **Restricts an interface to have only 1 abstract method.**
- Throws a compilation error if more than 1 abstract method is found.
- Can be used over: Type (class or interface or enum).

```java
@FunctionalInterface
public interface Bird {          // compile error: multiple non-overriding abstract methods found
    public boolean fly();
    public void eat();
}
```

(See [16 Functional Interface and Lambda](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md).)

### 3.5 `@SafeVarargs`

- Used to suppress the **"heap pollution" warning**.
- Used over methods and constructors which have **variable arguments** as a parameter.
- The method should be either `static` or `final` (i.e. methods which cannot be overridden).
- In Java 9, we can also use it on private methods too.

**What is heap pollution?** An object of one type (example `String`) storing the reference of another type object (example `Integer`).

```java
import java.util.ArrayList;
import java.util.List;

public class Log {

    // compiler warning: possible heap pollution from parameterized vararg type
    public static void printLogValues(List<Integer>... logNumbersList) {

        Object[] objectList = logNumbersList;

        List<String> stringValuesList = new ArrayList<>();
        stringValuesList.add("Hello");
        objectList[0] = stringValuesList;      // a List<String> is stored where a List<Integer> is expected: heap pollution
    }
}

// With @SafeVarargs the warning is suppressed (use it only when you are sure the code is safe)
public class Log2 {

    @SafeVarargs
    public static void printLogValues(List<Integer>... logNumbersList) {
        Object[] objectList = logNumbersList;
        List<String> stringValuesList = new ArrayList<>();
        stringValuesList.add("Hello");
        objectList[0] = stringValuesList;
    }
}
```

## 4. Annotations used over another annotations (META-ANNOTATIONS)

### 4.1 `@Target`

This meta-annotation will **restrict where to use the annotation**: either at a method, constructor, field etc.

```java
@Target(ElementType.METHOD)
public @interface Override {
}

@Target({ElementType.CONSTRUCTOR, ElementType.METHOD})
public @interface SafeVarargs {
}
```

**Element types:**

| ElementType | Applies to |
|---|---|
| `TYPE` | class, interface, enum |
| `FIELD` | fields |
| `METHOD` | methods |
| `PARAMETER` | method parameters |
| `CONSTRUCTOR` | constructors |
| `LOCAL_VARIABLE` | local variables |
| `ANNOTATION_TYPE` | other annotations |
| `PACKAGE` | packages |
| `TYPE_PARAMETER` | allows you to apply on generic types `<T>` |
| `TYPE_USE` | (Java 8 feature) allows you to use the annotation at all places where a type can be declared (like `List<@annotation String>`) |

### 4.2 `@Retention`

This meta-annotation tells **how the annotation will be stored in Java**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/18_Annotations_Notes-02.png)

- **`RetentionPolicy.SOURCE`:** annotations will be discarded by the compiler itself and will not be recorded in the `.class` file.
- **`RetentionPolicy.CLASS`:** annotations will be recorded in the `.class` file but will be ignored by the JVM at runtime.
- **`RetentionPolicy.RUNTIME`:** annotations will be recorded in the `.class` file and are available during runtime. Usage of reflection can be done.

```java
@Target(ElementType.METHOD)
@Retention(RetentionPolicy.SOURCE)
public @interface Override {
}
// Eagle with @Override on fly(): after compiling, the .class file has no trace of @Override

@Retention(RetentionPolicy.RUNTIME)
@Target({ElementType.CONSTRUCTOR, ElementType.METHOD})
public @interface SafeVarargs {
}
// the annotation is kept in the .class file and can be read at runtime
```

### 4.3 `@Documented`

- By default, annotations are **ignored when Java documentation (Javadoc) is generated.**
- With this meta-annotation, even annotations will come in the Java Docs.

```java
// NOT documented: @Override has RetentionPolicy.SOURCE and no @Documented,
// so the Javadoc of Eagle shows "public void fly()" without @Override

@Documented
@Retention(RetentionPolicy.RUNTIME)
@Target({ElementType.CONSTRUCTOR, ElementType.METHOD})
public @interface SafeVarargs {
}
// the Javadoc of Log shows:  @SafeVarargs public static void printLogValues(...)
```

### 4.4 `@Inherited`

- By default, annotations applied on a **parent class are not available to child classes**.
- But it is after this meta-annotation.
- This meta-annotation has no effect if the annotation is used on something other than a class.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/18_Annotations_Notes-03.png)

```java
@Inherited
@Target(ElementType.TYPE)
@Retention(RetentionPolicy.RUNTIME)
public @interface MyCustomAnnotationWithInherited {
}

@MyCustomAnnotationWithInherited
public class ParentClass {
}

public class ChildClass extends ParentClass {
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new ChildClass().getClass().getAnnotation(MyCustomAnnotationWithInherited.class));
    }
}
// Output: @MyCustomAnnotationWithInherited()     (without @Inherited the output would be: null)
```

### 4.5 `@Repeatable`

Allows us to use **the same annotation more than once at the same place.**

We cannot do this before Java 8:

```java
@Deprecated
@Deprecated                 // compile error: duplicate annotation
public class Eagle {
    public void fly() { }
}

@Target(ElementType.TYPE)
@Retention(RetentionPolicy.RUNTIME)
public @interface Category {
    String name();
}

@Category(name = "Bird")
@Category(name = "LivingThing")      // compile error without @Repeatable
public class Eagle2 {
    public void fly() { }
}
```

We need to use the **`@Repeatable`** meta-annotation:

```java
@Repeatable(Categories.class)
@interface Category {
    String name();
}

@Retention(RetentionPolicy.RUNTIME)
@interface Categories {                // the container annotation
    Category[] value();
}

@Category(name = "Bird")
@Category(name = "LivingThing")
@Category(name = "carnivorous")
public class Eagle {
    public void fly() { }
}
```

```java
public class Main {
    public static void main(String[] args) {
        Category[] categoryAnnotationArray = new Eagle().getClass().getAnnotationsByType(Category.class);
        for (Category annotation : categoryAnnotationArray) {
            System.out.println(annotation.name());
        }
    }
}
// Output:
// Bird
// LivingThing
// carnivorous
```

## 5. User defined or custom annotations

We can create our own annotation using the keyword **`@interface`**.

### Annotation with an empty body

```java
public @interface MyCustomAnnotation {
}

@MyCustomAnnotation
public class Eagle {
    public void fly() { }
}
```

### Annotation with a method (it is more like a field)

- No parameter, no body.
- The return type is restricted to **primitive, Class, String, enums, annotations and arrays of these types**.

```java
public @interface MyCustomAnnotation {
    String name();
}

@MyCustomAnnotation(name = "testing")
public class Eagle {
    public void fly() { }
}
```

### Annotation with an element with default values

- A default value **cannot be null**.

```java
public @interface MyCustomAnnotation {
    String name() default "hello";
}

@MyCustomAnnotation                    // name is "hello" now
public class Eagle {
    public void fly() { }
}
```

### Putting it together: define, apply and read at runtime

```java
import java.lang.annotation.*;
import java.lang.reflect.Method;

public class CustomAnnotationDemo {

    @Retention(RetentionPolicy.RUNTIME)       // must be RUNTIME to be read by reflection
    @Target(ElementType.METHOD)
    @interface Info {
        String name() default "hello";
        int priority() default 1;
    }

    static class Eagle {
        @Info(name = "testing", priority = 5)
        public void fly() { }

        @Info
        public void eat() { }
    }

    public static void main(String[] args) {
        for (Method m : Eagle.class.getDeclaredMethods()) {
            Info info = m.getAnnotation(Info.class);
            if (info != null) {
                System.out.println(m.getName() + " -> " + info.name() + ", " + info.priority());
            }
        }
    }
}
```

**In simple words:** `@Target` says where the sticky note may be placed, `@Retention` says how long it survives (source only, class file, or runtime), `@Documented` puts it in the Javadoc, `@Inherited` lets child classes see a parent's note, and `@Repeatable` allows the same note several times. To read a note while the program runs you need `RUNTIME` retention and reflection.

---

<!-- nav -->
⬅ [17 Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17_Java_Reflection_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [19 Exception Handling in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/19_Exception_Handling_Notes.md) ➡
<!-- nav -->
