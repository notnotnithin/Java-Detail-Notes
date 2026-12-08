# Java Reflection (Java #17)

<!-- nav -->
⬅ [16 Functional Interface and Lambda Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [18 Annotations in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/18_Annotations_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1cxxPVU7NrOr_TChkIXE1C7khli31UlIf/view?usp=drive_link

## 1. What is reflection?

Reflection is used to **examine the classes, methods, fields and interfaces at runtime**, and it is also possible to **change the behavior of the class** too.

For example:
- What all methods are present in the class
- What all fields are present in the class
- What is the return type of the method
- What is the modifier of the class
- What all interfaces the class has implemented
- Change the value of the public and private fields of the class, etc.

**In simple words:** normally you write code that already knows the class it works with. Reflection lets a program look at a class it knows nothing about at compile time, ask "what do you have?", and even call its methods or change its fields. Frameworks like Spring, Hibernate and JUnit work this way.

## 2. How to do reflection of classes?

To reflect a class, we first need to get an object of `Class`.

### What is this class `Class`?

- An instance of the class `Class` represents classes during runtime.
- The JVM creates **one `Class` object for each and every class which is loaded during runtime**.
- This `Class` object has **metadata information** about the particular class, like its methods, fields, constructors etc.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/17_Java_Reflection_Notes-01.png)

### How to get the `Class` object of a particular class? There are 3 ways

Assume that we have one class called `Bird`:

```java
class Bird { }
```

**1. Using the `forName()` method**

```java
// get the object of Class for getting the metadata information of the Bird class
Class birdClass = Class.forName("Bird");
```

**2. Using `.class`**

```java
Class birdClass = Bird.class;
```

**3. Using the `getClass()` method**

```java
Bird birdObj = new Bird();
Class birdClass = birdObj.getClass();
```

```java
public class ClassObjectDemo {
    static class Bird { }

    public static void main(String[] args) throws ClassNotFoundException {
        Class<?> a = Class.forName("ClassObjectDemo$Bird");   // full name (package + class) is needed
        Class<?> b = Bird.class;
        Class<?> c = new Bird().getClass();
        System.out.println(a == b && b == c);                  // true: one Class object per class
    }
}
```

## 3. Reflection of classes

```java
public class Eagle {
    public String breed;
    private boolean canSwim;

    public void fly() {
        System.out.println("fly");
    }

    public void eat() {
        System.out.println("eat");
    }
}
```

```java
public class Main {
    public static void main(String args[]) {
        Class eagleClass = Eagle.class;

        System.out.println(eagleClass.getName());
        System.out.println(Modifier.toString(eagleClass.getModifiers()));
    }
}
```

Output:

```
Eagle
public
```

### Methods available in the `Class` object

All of them are **`get` methods, not `set` methods**. The important ones:

| Method | What it gives |
|---|---|
| `getName()` | Name of the class |
| `getModifiers()` | Modifiers of the class (as an int; use `Modifier.toString(...)`) |
| `getPackage()` | Package of the class |
| `getInterfaces()` | Interfaces implemented by the class |
| `getSuperclass()` | The parent class |
| `getMethods()` | All **public** methods (including inherited ones) |
| `getDeclaredMethods()` | All **public and private** methods of this class only |
| `getFields()` | All public fields |
| `getDeclaredFields()` | All public and private fields |
| `getConstructors()` | Public constructors |
| `getDeclaredConstructors()` | All constructors, including private |
| `getMethod(name, parameterTypes...)` | One public method |
| `getDeclaredField(name)` | One field by name |

The package **`java.lang.reflect`** provides classes (`Method`, `Field`, `Constructor`, `Modifier` ...) that can be used to access and manipulate the value of fields, methods, constructors etc. These classes are generally returned by the above-listed `get` methods only.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/17_Java_Reflection_Notes-02.png)

## 4. Reflection of methods

```java
public class Eagle {
    public String breed;
    private boolean canSwim;

    public void fly() { System.out.println("fly"); }
    private void eat() { System.out.println("eat"); }
}
```

**All public methods** (`getMethods()`):

```java
public class Main {
    public static void main(String args[]) {
        Class eagleClass = Eagle.class;
        Method[] methods = eagleClass.getMethods();       // all public methods it will return

        for (Method method : methods) {
            System.out.println("Method name: " + method.getName());
            System.out.println("Return Type: " + method.getReturnType());
            System.out.println("Class Name: " + method.getDeclaringClass());
            System.out.println("*****");
        }
    }
}
// Method name: fly   Return Type: void   ... (plus public methods inherited from Object like wait, equals, toString ...)
```

**All public and private methods of the Eagle class only** (`getDeclaredMethods()`):

```java
Class eagleClass = Eagle.class;
Method[] methods = eagleClass.getDeclaredMethods();       // all public and private methods, only of the Eagle class

for (Method method : methods) {
    System.out.println("MethodName: " + method.getName());
}
// MethodName: fly
// MethodName: eat
```

### Invoking a method using reflection

```java
public class Eagle {

    Eagle() {
    }

    public void fly(int intParam, boolean boolParam, String strParm) {
        System.out.println("fly intParam: " + intParam + " boolParam: " + boolParam + " strParm: " + strParm);
    }
}
```

```java
public class Main {
    public static void main(String args[]) throws InstantiationException, IllegalAccessException, ClassNotFoundException {
        // 1. get the Class and create an object of it
        Class eagleClass = Class.forName("Eagle");
        Object eagleObject = eagleClass.newInstance();

        // 2. get the method with its name and parameter types
        Method flyMethod = eagleClass.getMethod("fly", int.class, boolean.class, String.class);

        // 3. invoke it on the object with the arguments
        flyMethod.invoke(eagleObject, 1, true, "hello");
    }
}
```

Output:

```
fly intParam: 1 boolParam: true strParm: hello
```

(`Class.newInstance()` is deprecated in newer Java versions; the modern way is `eagleClass.getDeclaredConstructor().newInstance()`. `invoke` also throws checked exceptions such as `NoSuchMethodException` and `InvocationTargetException`.)

## 5. Reflection of fields

```java
public class Eagle {
    public String breed;
    private boolean canSwim;

    public void fly() { System.out.println("fly"); }
    private void eat() { System.out.println("eat"); }
}
```

**Public fields only** (`getFields()`):

```java
Class eagleClass = Eagle.class;

// Get public fields with this
Field[] fields = eagleClass.getFields();
for (Field field : fields) {
    System.out.println("FieldName: " + field.getName());
    System.out.println("Type: " + field.getType());
    System.out.println("Modifier: " + Modifier.toString(field.getModifiers()));
    System.out.println("********");
}
```

```
FieldName: breed
Type: class java.lang.String
Modifier: public
********
```

**Both public and private fields** (`getDeclaredFields()`):

```java
Class eagleClass = Eagle.class;

// Get both public and private fields with this
Field[] fields = eagleClass.getDeclaredFields();
for (Field field : fields) {
    System.out.println("FieldName: " + field.getName());
    System.out.println("Type: " + field.getType());
    System.out.println("Modifier: " + Modifier.toString(field.getModifiers()));
    System.out.println("********");
}
```

```
FieldName: breed
Type: class java.lang.String
Modifier: public
********
FieldName: canSwim
Type: boolean
Modifier: private
********
```

### `get` methods supported by a `Field`

`get(Object obj)`, `getName()`, `getModifiers()`, `getType()`, `getAnnotation(...)`, `getBoolean(obj)`, `getByte(obj)`, `getChar(obj)`, `getDouble(obj)`, `getFloat(obj)`, `getInt(obj)`, `getLong(obj)`, `getShort(obj)`, `getDeclaringClass()`, `getGenericType()`, `getDeclaredAnnotations()` ...

### Setting the value of a public field

```java
public class Main {
    public static void main(String args[]) throws NoSuchFieldException, IllegalAccessException {
        Class eagleClass = Eagle.class;                                  // 1
        Eagle eagleObj = new Eagle();
        Field field = eagleClass.getDeclaredField("breed");              // 2
        field.set(eagleObj, "eagleBrownBreed");                          // 3
        System.out.println(eagleObj.breed);
    }
}
// Output: eagleBrownBreed
```

### Setting the value of a private field (the incorrect way)

```java
Class eagleClass = Eagle.class;
Eagle eagleObj = new Eagle();
Field field = eagleClass.getDeclaredField("canSwim");      // gets the private field
field.set(eagleObj, true);                                  // throws the exception below
```

```
Exception in thread "main" java.lang.IllegalAccessException:
Class Main can not access a member of class Eagle with modifiers "private"
```

### Setting the value of a private field (the correct way)

```java
public class Main {
    public static void main(String args[]) throws NoSuchFieldException, IllegalAccessException {
        Class eagleClass = Eagle.class;                                   // 1

        Eagle eagleObj = new Eagle();
        // Get both public and private fields with this
        Field field = eagleClass.getDeclaredField("canSwim");             // 2
        field.setAccessible(true);                                        // 3  switch off the access check
        field.set(eagleObj, true);                                        // 4
        if (field.getBoolean(eagleObj)) {
            System.out.println("value is set to true");
        }
    }
}
// Output: value is set to true
```

**In simple words:** a private field is private for normal code. With reflection you can still reach it, but you must first call `setAccessible(true)` to tell Java "I know what I am doing". That is how frameworks fill private fields.

## 6. Reflection of constructors

```java
public class Eagle {

    private Eagle() {
        // private constructor
    }

    public void fly() {
        System.out.println("fly");
    }
}
```

`new Eagle()` does not compile from outside because the constructor is private, but reflection can still use it:

```java
public class Main {
    public static void main(String args[]) throws InvocationTargetException, InstantiationException, IllegalAccessException {
        Class eagleClass = Eagle.class;                                                    // 1

        // to access the private constructor too.
        Constructor[] eagleConstructorList = eagleClass.getDeclaredConstructors();        // 2
        for (Constructor eagleConstructor : eagleConstructorList) {
            System.out.println("Modifier: " + Modifier.toString(eagleConstructor.getModifiers()));

            eagleConstructor.setAccessible(true);
            Eagle eagleObject = (Eagle) eagleConstructor.newInstance();
            eagleObject.fly();
        }
    }
}
```

Methods available on a `Constructor`: `getName()`, `getDeclaringClass()`, `getModifiers()`, `getParameterCount()`, `getParameterTypes()`, `getParameters()`, `getExceptionTypes()`, `getAnnotation(...)`, `getDeclaredAnnotations()`, `newInstance(...)`, `setAccessible(...)` etc.

**Note:** this is the reason a private-constructor singleton can be broken with reflection (see [12–13 Singleton](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md)); an enum singleton cannot be broken this way.

## 7. One complete runnable example

```java
import java.lang.reflect.*;

public class ReflectionDemo {

    static class Eagle {
        public String breed;
        private boolean canSwim;

        private Eagle() { }

        public void fly(int intParam, boolean boolParam, String strParm) {
            System.out.println("fly intParam: " + intParam + " boolParam: " + boolParam + " strParm: " + strParm);
        }

        private void eat() { System.out.println("eat"); }
    }

    public static void main(String[] args) throws Exception {
        Class<?> eagleClass = Eagle.class;
        System.out.println(eagleClass.getSimpleName() + " " + Modifier.toString(eagleClass.getModifiers()));

        // methods
        for (Method m : eagleClass.getDeclaredMethods()) {
            System.out.println("method: " + m.getName() + " returns " + m.getReturnType());
        }

        // private constructor
        Constructor<?> ctor = eagleClass.getDeclaredConstructors()[0];
        ctor.setAccessible(true);
        Object eagle = ctor.newInstance();

        // invoke a public method
        Method fly = eagleClass.getMethod("fly", int.class, boolean.class, String.class);
        fly.invoke(eagle, 1, true, "hello");

        // set a private field
        Field canSwim = eagleClass.getDeclaredField("canSwim");
        canSwim.setAccessible(true);
        canSwim.set(eagle, true);
        System.out.println("canSwim = " + canSwim.getBoolean(eagle));

        // invoke a private method
        Method eat = eagleClass.getDeclaredMethod("eat");
        eat.setAccessible(true);
        eat.invoke(eagle);
    }
}
```

---

<!-- nav -->
⬅ [16 Functional Interface and Lambda Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [18 Annotations in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/18_Annotations_Notes.md) ➡
<!-- nav -->
