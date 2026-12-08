# Optionals (Java 8–11) (Java #47)

<!-- nav -->
⬅ [46 Java 15: Text Blocks](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/46_Text_Blocks_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [48 Traditional File Handling via Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/48_Traditional_File_Handling_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/14g1osv4HfhVIZ2rSlHeOW6F3tVkjqGZq/view?usp=drive_link

## 1. What is the problem for which Optional was introduced?

Methods generally return `null` to indicate that a value is not present, and many times the client forgot to add the `null` check, which led to `NullPointerException`.

```java
public class UserRepository {

    public User findUserById(int id) {
        // If user not found, return null
        return null;
    }
}

public class Demo {

    public static void main(String[] args) {
        User user = new UserRepository().findUserById(1);
        // forgot to add null check
        System.out.println(user.getName());      // NullPointerException
    }
}
```

In other terms: earlier, methods did not have a way to tell the clients that the response value may or may not exist, and that forced the client to add repetitive null checks **across the project** to avoid `NullPointerException`.

```java
User user = new UserRepository().findUserById(1);
// forced client to add null check to avoid any chance of NPE
if (user != null) {
    System.out.println(user.getName());
}
```

## 2. `Optional<T>`

- Introduced in **Java 8**, to solve the null-return problem above.
- APIs or methods can now express their intention. For example, `Optional<User>` as return type tells the client that **the return value may or may not exist.**

```java
public Optional<User> findUserById(int id) {
    // ...
}

public class Demo {
    public static void main(String[] args) {
        Optional<User> userOptional = new UserRepository().findUserById(1);
        if (userOptional.isPresent()) {
            User user = userOptional.get();      // extract the value
            System.out.println(user.getName());
        }
    }
}
```

Many times engineers ask: earlier we put an `if` condition for the null check, now after using Optional we are still using an `if`, so what is the advantage?

### Advantages

- **Clients do not need to guess** whether the return value can be null or not. If they see `Optional<T>`, the developer is saying "the value may or may not exist".

```java
User findUserById(int id)               // return type does NOT tell the caller that null may come
Optional<User> findUserById(int id)     // API clearly says: value may be absent
```

- **The compiler forces us to handle the Optional return type.**

```java
Optional<User> u = repo.findUserById(1);
System.out.println(u.getName());        // this does not compile
```

- A `null` return gives us nothing, while Optional provides many utility methods to handle the response: `isPresent()`, `ifPresent()`, `orElse()`, `orElseGet()` etc. So at compile time itself we can avoid mistakes.

## 3. Major Optional methods

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/47_Optionals_Notes-01.png)

| Group | Methods |
|---|---|
| Creation | `Optional.of(value)`, `Optional.ofNullable(value)`, `Optional.empty()` |
| Presence checking | `isPresent()`, `isEmpty()` (Java 11) |
| Retrieving values | `get()`, `orElse(default)`, `orElseGet(Supplier)`, `orElseThrow()` (Java 10), `orElseThrow(Supplier)` |
| Transforming values | `map(Function)`, `flatMap(Function)`, `filter(Predicate)` |
| Action based | `ifPresent(Consumer)`, `ifPresentOrElse(Consumer, Runnable)` (Java 9) |
| Alternative selection | `Optional.or(Supplier<Optional>)` (Java 9) |
| Stream integration | `Optional.stream()` (Java 9) |

### `Optional<T>` class structure

```java
public final class Optional<T> {

    // Holds the actual value and its type is generic.
    private final T value;

    /*
      Static Optional object of unknown type (? wildcard) which holds null value.
      Whenever we need to return an empty Optional object, it does not create
      a new object every time, it just uses this.
    */
    private static final Optional<?> EMPTY = new Optional<>(null);

    // Constructor is private, so we directly cannot call: new Optional(value)
    private Optional(T value) {
        this.value = value;
    }
    // ...
}
```

## 4. Creation of an Optional object

### 1. `Optional.of(value)`

```java
public static <T> Optional<T> of(T value) {
    if (value == null) {
        throw new NullPointerException("Value must not be null");
    }
    return new Optional<>(value);
}
```

- A static method, used to create a **non-empty** Optional object.
- If null is passed, it will throw `NullPointerException`.

```java
public Optional<String> getUserName(String value) {
    return Optional.of(value);
}
```

### 2. `Optional.ofNullable(value)`

```java
public static <T> Optional<T> ofNullable(T value) {
    return value == null ? EMPTY : new Optional<>(value);
}
```

- A static method, used to create an Optional object which **may or may not** contain a non-null value.

```java
public Optional<String> getUserName(String value) {
    return Optional.ofNullable(value);
}
```

### 3. `Optional.empty()`

Returns a **shared, immutable empty Optional instance** representing "no value present".

```java
private static final Optional<?> EMPTY = new Optional<>(null);

public static <T> Optional<T> empty() {
    Optional<T> t = (Optional<T>) EMPTY;
    return t;
}
```

```java
public void getUserName() {
    // both point to the same empty object
    Optional<String> s = Optional.empty();
    Optional<Integer> i = Optional.empty();
}
```

## 5. Presence checking

### 1. `isPresent()`

```java
public boolean isPresent() {
    return value != null;
}
```

It checks whether the Optional object holds a non-null value, and returns `true` if the value exists, else `false`.

```java
// MyStringUtil class
public Optional<String> getUserName() {
    return Optional.of("val");
}

// Client usage
MyStringUtil myObj = new MyStringUtil();
Optional<String> output = myObj.getUserName();
if (output.isPresent()) {
    // do something
}
```

### 2. `isEmpty()`

```java
public boolean isEmpty() {
    return value == null;
}
```

- Introduced in **Java 11**.
- It is simply the logical negation of `isPresent()` and provides a more readable way to check if an Optional object is empty.

```java
Optional<String> output = myObj.getUserName();
if (output.isEmpty()) {
    // do something
}
```

Before Java 11 we needed `!output.isPresent()`.

## 6. Retrieving values

### 1. `get()`

```java
public T get() {
    if (value == null) {
        throw new NoSuchElementException("No value present");
    }
    return value;
}
```

If the value is present it returns it, else throws an exception.

```java
// usecase 1
Optional<String> userNameOptional = Optional.of("Shrayansh");
if (userNameOptional.isPresent()) {
    String output = userNameOptional.get();
}

// usecase 2
Optional<String> userNameOptional = Optional.empty();
String output = userNameOptional.get();      // NoSuchElementException
```

### 2. `orElse(default)`

```java
public T orElse(T other) {
    return value != null ? value : other;
}
```

- If the value is present it returns it, else returns the provided default.
- So there is no need for an additional `if` with `isPresent()`: we can pass a default value, and when the value is null the default is returned.

```java
// usecase 1
Optional<String> userNameOptional = Optional.of("Shrayansh");
String output = userNameOptional.orElse("defaultUserName");     // returns Shrayansh

// usecase 2
Optional<String> userNameOptional = Optional.empty();
String output = userNameOptional.orElse("defaultUserName");     // returns defaultUserName
```

### 3. `orElseGet(Supplier)`

```java
public T orElseGet(Supplier<? extends T> supplier) {
    return value != null ? value : supplier.get();
}

@FunctionalInterface
public interface Supplier<T> {
    T get();
}
```

- When the default value requires custom computation, use `orElseGet`.
- If the value is present it returns it, else it executes the lambda expression (Supplier) to compute the default value.

```java
// usecase 1
Optional<String> userNameOptional = Optional.of("Shrayansh");
String output = userNameOptional.orElseGet(() -> {
    return "default value";
});                                                  // returns Shrayansh

// usecase 2
Optional<String> userNameOptional = Optional.empty();
// lambda expression will execute and returns default value
String output = userNameOptional.orElseGet(() -> {
    return "default value";
});
```

The difference to `orElse`: the argument of `orElse` is always evaluated, the Supplier of `orElseGet` runs only when the Optional is empty.

### 4. `orElseThrow()`

- Introduced in **Java 10**.
- If the value is present return it, else throw `NoSuchElementException`.

```java
public T orElseThrow() {
    if (value == null) {
        throw new NoSuchElementException("No value present");
    }
    return value;
}
```

```java
// usecase 1
Optional<String> userNameOptional = Optional.of("Shrayansh");
String output = userNameOptional.orElseThrow();      // returns Shrayansh

// usecase 2
Optional<String> userNameOptional = Optional.empty();
String output = userNameOptional.orElseThrow();      // throws NoSuchElementException
```

### 5. `orElseThrow(Supplier)`

If the value is present return it, else it will execute our custom logic to create and throw a custom exception.

```java
public <X extends Throwable> T orElseThrow(Supplier<? extends X> exceptionSupplier) throws X {
    if (value != null) {
        return value;
    } else {
        throw exceptionSupplier.get();
    }
}
```

```java
// usecase 1
Optional<String> userNameOptional = Optional.of("Shrayansh");
String output = userNameOptional.orElseThrow(() -> new IllegalArgumentException("user not found"));   // returns Shrayansh

// usecase 2
Optional<String> userNameOptional = Optional.empty();
String output = userNameOptional.orElseThrow(() -> new IllegalArgumentException("user not found"));   // throws IllegalArgumentException
```

## 7. Transforming values

Optional `map(Function)`, `flatMap(Function)` and `filter(Predicate)` are conceptually similar to Stream `map`, `flatMap` and `filter`, so check Stream first ([28 Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md)).

**Difference:**

- **Stream:** transforms 0...N elements (a collection).
- **Optional:** transforms 0 or 1 element, as Optional is a wrapper of only 1 value.

### 1. `map(Function)`

- It is used to transform an element.
- Like in a stream, it is an intermediate operation. In Stream the input is a stream and after the map operation the transformation output is also a stream. Similarly in Optional, the input is `Optional<T>` and after the map operation the output is also `Optional<U>`.

```java
public <U> Optional<U> map(Function<? super T, ? extends U> mapper) {
    // Mapper i.e. lambda expression, should not be null
    Objects.requireNonNull(mapper);
    // Value should not be null
    if (isEmpty()) {
        return empty();
    } else {
        /* Runs the functional interface method (via lambda expression)
           and its output is wrapped again in Optional. */
        return Optional.ofNullable(mapper.apply(value));
    }
}
```

```java
// MyStringUtil class
public Optional<String> getUserName() {
    return Optional.of("Shrayansh");
}

// client usage
MyStringUtil myObj = new MyStringUtil();
Optional<String> outputOptional = myObj.getUserName();
Optional<Integer> lengthOptional = outputOptional.map((String val) -> {
    int len = val.length();
    return len;
});
System.out.println(lengthOptional.get());     // prints 9
```

### 2. `flatMap(Function)`

The problem with Optional `map`: what if the function (lambda expression) is also returning an Optional? Then we get a **nested Optional**, which is not recommended.

```java
Optional<Optional<Integer>> lengthOptional = outputOptional.map((String val) -> {
    int len = val.length();
    return Optional.of(len);
});
```

So whenever this is the scenario, **use `flatMap` instead of `map`:**

```java
public <U> Optional<U> flatMap(Function<? super T, ? extends Optional<? extends U>> mapper) {
    Objects.requireNonNull(mapper);
    if (isEmpty()) {
        return empty();
    } else {
        Optional<U> r = (Optional<U>) mapper.apply(value);
        return Objects.requireNonNull(r);
    }
}
```

```java
Optional<Integer> lengthOptional = outputOptional.flatMap((String val) -> {
    int len = val.length();
    return Optional.of(len);
});
System.out.println(lengthOptional.get());     // prints 9
```

### 3. `filter(Predicate)`

In a stream, the purpose of filter is to select particular values from a collection based on a condition:

```java
Stream<String> nameStream = Stream.of("HELLO", "EVERYBODY", "HOW", "ARE", "YOU", "DOING");

Stream<String> filteredStream = nameStream.filter((String name) -> name.length() <= 3);

List<String> filteredNameList = filteredStream.collect(Collectors.toList());

System.out.println(filteredNameList);     // [HOW, ARE, YOU]
```

In Optional, **filter keeps the value only if it matches the condition, else it returns `Optional.empty()`.**

```java
public Optional<T> filter(Predicate<? super T> predicate) {
    Objects.requireNonNull(predicate);
    if (isEmpty()) {
        return this;
    } else {
        return predicate.test(value) ? this : empty();
    }
}
```

```java
// usecase-1
Optional<String> outputOptional = Optional.of("Shrayansh");
outputOptional = outputOptional.filter((String val) -> {
    return val.length() > 10;
});
System.out.println(outputOptional.isPresent());     // prints false

// usecase-2
Optional<String> outputOptional = Optional.of("Shrayansh");
outputOptional = outputOptional.filter((String val) -> {
    return val.length() <= 9;
});
System.out.println(outputOptional.isPresent());     // prints true
```

## 8. Action based methods

### 1. `ifPresent(Consumer)`

If the value is present, execute the given action, else do nothing.

```java
public void ifPresent(Consumer<? super T> action) {
    if (value != null) {
        action.accept(value);
    }
}
```

```java
// usecase-1
Optional<String> userNameOptional = Optional.of("Shrayansh");
userNameOptional.ifPresent((String val) -> {
    // logic here
    System.out.println("executing my action here");
});
// "executing my action here" will get printed

// usecase-2
Optional<String> userNameOptional = Optional.empty();
userNameOptional.ifPresent((String val) -> {
    System.out.println("executing my action here");
});
// value is null, so nothing will execute here
```

### 2. `ifPresentOrElse(Consumer, Runnable)`

Introduced in **Java 9**.

```java
public void ifPresentOrElse(Consumer<? super T> action, Runnable emptyAction) {
    if (value != null) {
        action.accept(value);
    } else {
        emptyAction.run();
    }
}
```

```java
// usecase-1
Optional<String> userNameOptional = Optional.of("Shrayansh");

userNameOptional.ifPresentOrElse(
        (String name) -> System.out.println("User found: " + name),   // Consumer
        () -> System.out.println("User not found")                    // Runnable
);
// Output: User found: Shrayansh

// usecase-2
Optional<String> userNameOptional = Optional.empty();
// same call
// Output: User not found
```

## 9. Alternative selection

### `Optional.or(Supplier<Optional>)`

- Introduced in **Java 9**.
- Similar to `orElseGet()`: if the value is present return it, else execute the lambda expression (Supplier) to compute the default value.
- **One difference:** `orElseGet` returns `T` (a value), `or` returns `Optional<T>`.

```java
public Optional<T> or(Supplier<? extends Optional<? extends T>> supplier) {
    Objects.requireNonNull(supplier);
    if (isPresent()) {
        return this;
    } else {
        Optional<T> r = (Optional<T>) supplier.get();
        return Objects.requireNonNull(r);
    }
}
```

```java
// orElseGet() example:
Optional<String> userNameOptional = Optional.empty();
// lambda expression will execute and returns default value
String output = userNameOptional.orElseGet(() -> {
    return "default value";
});

// or() example:
Optional<String> userNameOptional = Optional.empty();
// lambda expression will execute and returns another Optional object
Optional<String> output = userNameOptional.or(() -> {
    return Optional.of("default value");
});

// or() another usecase:
Optional<String> userNameOptional = Optional.of("Shrayansh");
// returns original Optional object itself, lambda expression will not execute
Optional<String> output = userNameOptional.or(() -> Optional.of("default value"));
```

### Realistic use case of `or`

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/47_Optionals_Notes-02.png)

```java
Optional<User> user =
        findFromCache()
        .or(() -> findFromMainDatabase())
        .or(() -> findFromBackupDB());
```

Execution stops as soon as a value is found.

## 10. Stream integration

### `Optional.stream()`

- Introduced in **Java 9**.
- Converts the Optional into a Stream.
- If the value is empty, it creates an empty stream.

```java
public Stream<T> stream() {
    if (isEmpty()) {
        return Stream.empty();
    } else {
        return Stream.of(value);
    }
}
```

```java
Optional<String> nameOpt = Optional.of("Shrayansh");
nameOpt.stream()
       .forEach((String name) -> System.out.println(name));     // prints Shrayansh
```

But one question comes: Optional only holds 1 value, why do we need to convert it to a stream?

When we are working with a Stream and invoke a method, and if that method returns `Optional<T>`, then to plug the Optional into the Stream pipeline this is required.

Without `Optional.stream()`:

```java
public class UserDetails {

    private String email;

    public UserDetails(String email) {
        this.email = email;
    }

    public Optional<String> getEmail() {
        return Optional.ofNullable(email);
    }
}

// client usage
List<UserDetails> users = Arrays.asList(
        new UserDetails("a@gmail.com"),
        new UserDetails(null),
        new UserDetails("b@gmail.com"),
        new UserDetails(null)
);

// Notice that now within the Stream we are dealing with Optional,
// and with more complex use cases this also gets complicated.
List<String> emails =
        users.stream()
             .map((UserDetails user) -> user.getEmail())
             .filter((Optional<String> mail) -> mail.isPresent())
             .map((Optional<String> mail) -> mail.get())
             .collect(Collectors.toList());

System.out.println(emails);     // prints [a@gmail.com, b@gmail.com]
```

So, using `Optional.stream()`, we convert the Optional to a Stream itself:

```java
List<String> emails =
        users.stream()
             .map((UserDetails user) -> user.getEmail())
             .flatMap((Optional<String> mail) -> mail.stream())
             .collect(Collectors.toList());

System.out.println(emails);     // prints [a@gmail.com, b@gmail.com]
```

## 11. Where not to use Optional

### 1. Class variable

```java
class User {
    private Optional<String> name;     // bad design
}
```

Every access now requires:

```java
user.getName().orElse("default")
```

This will break existing frameworks: JSON serialization, Lombok, Hibernate/JPA etc.

### 2. Method parameter

```java
public void createUser(Optional<String> email)     // bad design
{
    ...
}
```

Now it will create confusion. What if I send like this:

```java
createUser(Optional.of("Shrayansh"));   // value is present
createUser(Optional.empty());           // value is missing
createUser(null);                       // the Optional itself is null; now we first need a null check
                                        // for the Optional, before even doing isPresent() or get(), else it will throw NPE
```

### 3. Serializable class

```java
class UserDTO implements Serializable {
    private Optional<String> name;     // bad design
}
```

- JSON serialization might not work out of the box, as most serializers (Jackson) expect standard getter and setter methods.
- Even if it works, the JSON payload may also include the internal structure of Optional, which increases our payload size.

Instead of `{ "name": "A" }` we may get `{ "name": { "present": true, "value": "A" } }`.

### 4. DAO layer return types

```java
public Optional<String> getNameFromDB(...)    // not recommended at the DAO layer, even though we are using Optional in the return type only
```

Let us understand with this:

```java
ResultSet rs = statement.executeQuery("SELECT mail FROM User WHERE id = 2");

if (rs.next()) {
    String mail = rs.getString("mail");
    System.out.println(mail);     // this will print null
}
```

JDBC returns `null` for SQL NULL, so the contract is clear: **SQL NULL → Java null**.

But if we change it and say "whenever any DB value is NULL, I want to represent it with Optional", then what we are doing is **SQL NULL → Java null → `Optional.empty()`**:

```java
public Optional<String> getNameFromDB(int id) {
    ResultSet rs = statement.executeQuery("SELECT mail FROM User WHERE id = 2");
    String name = rs.getString("mail");     // may be null
    return Optional.ofNullable(name);
}
```

Now:

- Every DAO method forces Optional handling.
- Every service must handle Optional.

This spreads Optional everywhere. So instead of isolating null handling, you pollute the whole call chain (from Controller to DAO layer).

### Recommendation

The best place to use Optional is the **Service layer**, because:

- It can take the decision on what to pass to the client ultimately. No matter what value you get from the DB or by calling another external service, your service layer performs the business logic and takes the decision on what goes out of the application.
- We can control the usage of Optional for specific business flows only.

## 12. Runnable demo (Java 11 or later)

```java
import java.util.*;
import java.util.stream.*;

public class OptDemo {

    static class UserDetails {
        private String email;
        UserDetails(String email) { this.email = email; }
        Optional<String> getEmail() { return Optional.ofNullable(email); }
    }

    public static void main(String[] args) {
        Optional<String> name = Optional.of("Shrayansh");
        Optional<String> none = Optional.empty();

        System.out.println(name.isPresent() + " " + none.isEmpty());       // true true
        System.out.println(name.orElse("defaultUserName"));                // Shrayansh
        System.out.println(none.orElse("defaultUserName"));                // defaultUserName
        System.out.println(none.orElseGet(() -> "default value"));         // default value
        try { none.orElseThrow(); } catch (NoSuchElementException e) { System.out.println("NoSuchElementException"); }
        try { none.orElseThrow(() -> new IllegalArgumentException("user not found")); }
        catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }
        try { Optional.of(null); } catch (NullPointerException e) { System.out.println("NPE from of(null)"); }
        System.out.println(Optional.ofNullable(null).isPresent());         // false

        System.out.println(name.map(String::length).get());                // 9
        Optional<Optional<Integer>> nested = name.map(v -> Optional.of(v.length()));
        Optional<Integer> flat = name.flatMap(v -> Optional.of(v.length()));
        System.out.println(nested.get().get() + " " + flat.get());         // 9 9

        System.out.println(name.filter(v -> v.length() > 10).isPresent()); // false
        System.out.println(name.filter(v -> v.length() <= 9).isPresent()); // true

        name.ifPresent(v -> System.out.println("executing my action here"));
        none.ifPresent(v -> System.out.println("never printed"));
        name.ifPresentOrElse(v -> System.out.println("User found: " + v), () -> System.out.println("User not found"));
        none.ifPresentOrElse(v -> System.out.println("User found: " + v), () -> System.out.println("User not found"));

        System.out.println(none.or(() -> Optional.of("default value")).get());   // default value
        System.out.println(name.or(() -> Optional.of("default value")).get());   // Shrayansh

        name.stream().forEach(System.out::println);                        // Shrayansh

        List<UserDetails> users = Arrays.asList(new UserDetails("a@gmail.com"), new UserDetails(null),
                new UserDetails("b@gmail.com"), new UserDetails(null));
        List<String> emails = users.stream().map(UserDetails::getEmail).flatMap(Optional::stream).collect(Collectors.toList());
        System.out.println(emails);                                        // [a@gmail.com, b@gmail.com]
    }
}
```

**In simple words:** `Optional<T>` is a box that holds a value or is empty. Instead of returning `null` and hoping the caller checks, the method returns the box, and the caller must open it properly: `orElse` (use a default), `orElseThrow` (fail clearly), `ifPresent` (do something only if there), `map/filter` (transform it without unwrapping). Use it for return values, not for fields, parameters or DTOs.

---

<!-- nav -->
⬅ [46 Java 15: Text Blocks](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/46_Text_Blocks_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [48 Traditional File Handling via Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/48_Traditional_File_Handling_Notes.md) ➡
<!-- nav -->
