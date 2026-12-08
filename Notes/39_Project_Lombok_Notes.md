# Project Lombok (Java #39)

<!-- nav -->
⬅ [38 ThreadLocal and Virtual Thread vs Platform Thread](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38_Virtual_Thread_vs_Normal_Thread_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [40 Java 21: SequencedCollection, SequencedSet and SequencedMap](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40_Sequenced_Collection_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1griShscTmjIpPz1gO1fO-MmvnPPWXtCI/view?usp=drive_link

## 1. What is Lombok?

- A Java library which helps to **reduce boilerplate code using annotations**.
- During compilation, it **processes the annotations and injects code** into our Java classes.
- Compatible with Java 6 and all later versions.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/39_Project_Lombok_Notes-01.png)

**In simple words:** you write `@Getter` and Lombok writes `getName()` for you while compiling. The `.java` file stays short, the `.class` file contains the full code.

## 2. Setup

**pom.xml**

```xml
<dependency>
    <groupId>org.projectlombok</groupId>
    <artifactId>lombok</artifactId>
    <version>1.18.30</version>
    <scope>provided</scope>
</dependency>
```

(`provided` scope: needed only at compile time, not at runtime.)

Using it:

```java
import lombok.val;

public class LombokTest {
    public static void main(String args[]) {
        val temp = "hello";
        System.out.println(temp);
    }
}
```

IntelliJ shows a **compilation error** on `val`, but if we run the code it works fine and prints `hello`. How so?

- Lombok adds the code **at compile time**. The decompiled `.class` file simply has `String temp = "hello";`.
- But our **IDE does not see the code which Lombok generates**, so it shows a red error even though compilation works.

**Fix:** add the **Lombok plugin** to the IDE and **enable annotation processing**, so that the IDE simulates what Lombok generates.

- IntelliJ: Settings → Plugins → install **Lombok**.
- IntelliJ: Settings → Build, Execution, Deployment → Compiler → **Annotation Processors** → tick **Enable annotation processing**.

After that the IDE shows no error.

## 3. The 10 frequently used Lombok features

### 1. `val` and `var`

- Instead of writing the type, we use these as the type of a **local variable** declaration.
- The type is **inferred from the initializer expression**.
- Works **only for local variables** (not for fields or parameters).
- `val` = marks the local variable immutable (made `final`).
- `var` = local variable not marked as final.
- Initialization is required, as the type is inferred from it.

```java
val a = 10;
a = 30;          // error: Cannot assign a value to final variable 'a'

var b = 10;
b = 30;          // fine
```

(Plain Java 10+ also has `var`. Lombok's `val` is the `final var`.)

### 2. `@NonNull`

- Generates a **null check** statement and throws `NullPointerException` if the value is null.
- Can be used on **parameters** of a method or constructor.

```java
// .java
import lombok.NonNull;

public class NonNullExample {
    public void demoMethod(@NonNull String name) {
        System.out.println(name);
    }
}
```

```java
// generated .class (equivalent)
public void demoMethod(@NonNull String name) {
    if (name == null) {
        throw new NullPointerException("name is marked non-null but is null");
    } else {
        System.out.println(name);
    }
}
```

### 3. Getters and Setters

We can annotate any field with `@Getter` or `@Setter` to let Lombok generate the default getter and setter.

```java
// .java
public class TestPojo {

    @Getter @Setter
    String name;

    @Getter @Setter
    boolean committeeMember;
}
```

```java
// generated .class (equivalent)
public class TestPojo {
    String name;
    boolean committeeMember;

    public TestPojo() { }

    public String getName() { return this.name; }
    public void setName(final String name) { this.name = name; }

    public boolean isCommitteeMember() { return this.committeeMember; }      // boolean getter starts with "is"
    public void setCommitteeMember(final boolean committeeMember) { this.committeeMember = committeeMember; }
}
```

**Access level.** By default the generated methods are **public**, but we can control it:

```java
@Getter(AccessLevel.PRIVATE) @Setter(AccessLevel.PROTECTED)
String name;
// generates: private String getName()  and  protected void setName(String name)
```

**At class level.** We can also put the annotations on the class:

- `@Getter` is applied to **all non-static fields**.
- `@Setter` is applied to **all non-static and non-final fields**.

```java
@Getter @Setter
public class TestPojo {
    String name;
    boolean committeeMember;
    static int maxTime = 100;      // static: no getter/setter generated
}
```

To skip one field when using the class-level annotation, use `AccessLevel.NONE`:

```java
@Getter @Setter
public class TestPojo {

    @Setter(AccessLevel.NONE)
    String name;                   // getName() yes, setName() no

    boolean committeeMember;
}
```

### 4. `@ToString`

- Generates the `toString()` method.
- Output is the class name followed by parentheses containing the (non-static) fields, separated by commas.

```java
@ToString
public class TestPojo {
    String name;
    boolean committeeMember;
}
// generated:
// public String toString() {
//     return "TestPojo(name=" + this.name + ", committeeMember=" + this.committeeMember + ")";
// }
```

**Excluding one specific field:**

```java
@ToString
public class TestPojo {
    String name;

    @ToString.Exclude
    boolean committeeMember;
}
// "TestPojo(name=" + this.name + ")"
```

**Skipping the field names:**

```java
@ToString(includeFieldNames = false)
public class TestPojo { String name; boolean committeeMember; }
// "TestPojo(" + this.name + ", " + this.committeeMember + ")"
```

**Explicitly selecting the fields:**

```java
@ToString(onlyExplicitlyIncluded = true)
public class TestPojo {
    String name;

    @ToString.Include
    boolean committeeMember;
}
// "TestPojo(committeeMember=" + this.committeeMember + ")"
```

### 5. `@NoArgsConstructor`, `@RequiredArgsConstructor`, `@AllArgsConstructor`

| Annotation | Generates |
|---|---|
| `@NoArgsConstructor` | a no-arg constructor |
| `@AllArgsConstructor` | a constructor with **all** fields |
| `@RequiredArgsConstructor` | a constructor with only **final** and **`@NonNull`** fields |

```java
@NoArgsConstructor
@AllArgsConstructor
@RequiredArgsConstructor
public class TestPojo {
    String name;
    boolean committeeMember;
    @NonNull Integer age;
}
```

Generated:
- `TestPojo()`
- `TestPojo(String name, boolean committeeMember, Integer age)`: with a null check on `age`
- `TestPojo(Integer age)`: only the `@NonNull` field, also with the null check

### 6. `@EqualsAndHashCode`

We have already seen the **equals and hashCode contract** in the HashMap internal working note ([25–27 HashMap, LinkedHashMap, Set](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/25_26_27_HashMap_LinkedHashMap_Set_Notes.md)). We can use Lombok to generate this code for us. **By default it uses all non-static and non-transient fields.**

```java
@EqualsAndHashCode
public class TestPojo {
    String name;

    @EqualsAndHashCode.Exclude
    boolean committeeMember;

    static int maxTerm = 10;
}
```

Generated (shortened): `equals(Object o)` checks `o == this`, then `instanceof TestPojo`, then `canEqual`, then compares `name` (null-safe). `hashCode()` starts with `result = 1` and does `result = result * 59 + (name == null ? 43 : name.hashCode())`. The excluded and static fields are left out.

### 7. `@Data`

A shortcut for:

- `@ToString`
- `@EqualsAndHashCode`
- `@Getter` on all fields
- `@Setter` on all non-final fields
- `@RequiredArgsConstructor`

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/39_Project_Lombok_Notes-02.png)

```java
@Data
public class TestPojo {
    String name;
    final Integer age;
    @NonNull String address;
}
```

Generated: a constructor `TestPojo(Integer age, String address)` (the final and `@NonNull` fields, with the null check on address), `getName()`, `getAge()`, `getAddress()`, `setName(...)`, `setAddress(...)` (with the null check), plus `equals`, `canEqual`, `hashCode` and `toString` ("TestPojo(name=..., age=..., address=...)"). There is no `setAge` since `age` is final.

### 8. `@Value`

The **immutable version of `@Data`**.

- All fields are made `private` and `final`.
- **Setters are not generated.**
- The **class itself is made `final`**.
- Like `@Data`, `toString`, `equals` and `hashCode` are generated.
- `@Getter` on all fields.
- `@RequiredArgsConstructor` (since all fields are final, the constructor with all fields is generated, so it is equivalent to `@AllArgsConstructor`).

```java
@Value
public class TestPojo {
    String name;
    final Integer age;
    @NonNull String address;
}
// generated: public final class TestPojo { private final String name; private final Integer age;
//            private final String address; ...constructor(name, age, address), getters, equals, hashCode, toString }
```

### 9. `@Builder`

We have already discussed the Builder pattern in the LLD playlist (see the LLD notes). Lombok generates the whole builder for us.

```java
@Builder
public class TestPojo {
    String name;
    Integer age;
}
```

Generated: an all-args constructor, a static `builder()` method, and a static inner class `TestPojoBuilder` with a method for every field (each returns `this`), a `build()` method and a `toString()`.

Using it:

```java
public class LombokTest {
    public static void main(String args[]) {
        TestPojo object = TestPojo.builder().age(20).name("xyz").build();
    }
}
```

### 10. `@Cleanup`

It ensures that the given **resource is automatically cleaned up before the execution path exits the current scope**.

```java
public class TestPojo {
    public void readFile(String path) throws IOException {
        @Cleanup InputStream in = new FileInputStream(path);
        byte[] data = in.readAllBytes();
        System.out.println(new String(data));
    }
}
```

Generated:

```java
public void readFile(String path) throws IOException {
    InputStream in = new FileInputStream(path);
    try {
        byte[] data = in.readAllBytes();
        System.out.println(new String(data));
    } finally {
        if (Collections.singletonList(in).get(0) != null) {
            in.close();
        }
    }
}
```

(Plain Java has a similar feature, `try-with-resources`, which is the usual choice today.)

## 4. Plain Java equivalent you can run

Lombok needs the jar, so here is what `@Value` + `@Builder` boil down to in plain Java:

```java
public final class TestPojo {
    private final String name;
    private final Integer age;

    private TestPojo(String name, Integer age) { this.name = name; this.age = age; }

    public String getName() { return name; }
    public Integer getAge() { return age; }

    @Override public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof TestPojo)) return false;
        TestPojo other = (TestPojo) o;
        return java.util.Objects.equals(name, other.name) && java.util.Objects.equals(age, other.age);
    }
    @Override public int hashCode() { return java.util.Objects.hash(name, age); }
    @Override public String toString() { return "TestPojo(name=" + name + ", age=" + age + ")"; }

    public static Builder builder() { return new Builder(); }

    public static class Builder {
        private String name;
        private Integer age;
        public Builder name(String name) { this.name = name; return this; }
        public Builder age(Integer age) { this.age = age; return this; }
        public TestPojo build() { return new TestPojo(name, age); }
    }

    public static void main(String[] args) {
        TestPojo p = TestPojo.builder().age(20).name("xyz").build();
        System.out.println(p);       // TestPojo(name=xyz, age=20)
    }
}
```

**In simple words:** Lombok is a code writer that runs inside the compiler. `@Getter/@Setter` = accessors, `@ToString`, `@EqualsAndHashCode` = the usual overrides, `@XxxArgsConstructor` = constructors, `@Data` = the common bundle, `@Value` = the same but immutable, `@Builder` = builder pattern, `@Cleanup` = auto close, `@NonNull` = null check, `val/var` = type inference. Remember to install the IDE plugin and enable annotation processing.

---

<!-- nav -->
⬅ [38 ThreadLocal and Virtual Thread vs Platform Thread](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38_Virtual_Thread_vs_Normal_Thread_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [40 Java 21: SequencedCollection, SequencedSet and SequencedMap](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40_Sequenced_Collection_Notes.md) ➡
<!-- nav -->
