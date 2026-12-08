# Java Memory Management and Garbage Collector (Java #9)

<!-- nav -->
⬅ [07–08 Methods and Constructors in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/07_08_Methods_and_Constructors_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [10–11 Classes and Generic Classes in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10_11_Classes_and_Generic_Classes_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1VLbaVl69r9FlKw2q_nI4qS6mlGx1t9Js/view?usp=drive_link

## 1. The two types of memory

There are 2 types of memory which Java creates, and the JVM manages both:
1. **Stack**
2. **Heap**

### Stack memory
- Stack stores **temporary variables** and a separate memory block for each method.
- It stores **primitive data types**.
- It stores the **reference of heap objects**:
  - Strong reference
  - Weak reference
    - Soft reference
- **Each thread has its own stack memory.**
- Variables within a **scope** are only visible, and as soon as a variable goes out of scope it gets deleted from the stack (in **LIFO** order).
- When the stack memory goes full, it throws `java.lang.StackOverflowError`.

```java
public class StackOverflowDemo {
    static int depth = 0;

    static void recurse() {
        depth++;
        recurse();                 // never stops: every call adds a new block on the stack
    }

    public static void main(String[] args) {
        try {
            recurse();
        } catch (StackOverflowError e) {
            System.out.println("Stack is full after about " + depth + " calls");
        }
    }
}
```

### Heap memory
- Stores **objects**, and there is **no order** of allocating the memory.
- The **Garbage Collector** is used to delete unreferenced objects from the heap.
  - **Mark and Sweep** algorithm.
  - Types of garbage collector: Serial GC, Parallel GC, G1 and CMS (Concurrent Mark and Sweep).
- Heap memory is **shared with all the threads**.

**In simple words:** the stack is a small, fast, tidy pile where each method call gets its own block of local variables, and the block disappears when the method ends. The heap is the big open store room where all objects live, and nobody tidies it up by hand: the garbage collector removes objects that nobody points to anymore.

## 2. Walk-through with an example

```java
public class MemoryManagement {

    public static void main(String args[]) {
        int primitiveVariable1 = 10;                  // primitive data type
        Person personObj = new Person();              // object
        String stringLiteral = "24";                  // string literal
        MemoryManagement memObj = new MemoryManagement();
        memObj.memoryManagementTest(personObj);
    }

    private void memoryManagementTest(Person personObj) {
        Person personObj2 = personObj;                // reference to the same object
        String stringLiteral2 = "24";                 // string literal
        String stringLiteral3 = new String("24");     // String object
    }
}

class Person { }
```

Memory for this code:

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/09_Memory_Management_and_Garbage_Collector_Notes-01.png)

- The scope for `main()` holds `primitiveVariable1 = 10`, `personObj`, `stringLiteral` and `memObj`.
- The scope for `memoryManagementTest()` (a separate block on top) holds `personObj2`, `stringLiteral2` and `stringLiteral3`.
- Literals like `"24"` point into the **String Constant Pool** (inside the heap). `new String("24")` creates a separate String object in the heap.
- `personObj` and `personObj2` both point to the **same** `Person` object.

**What happens as the code finishes**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/09_Memory_Management_and_Garbage_Collector_Notes-02.png)

1. As soon as we encounter the closing bracket of `memoryManagementTest`, its scope ends and it deletes its scope, so all of that block of the stack gets deleted (in LIFO order).
2. Control comes back to `main()`. Since nothing is there after calling `memoryManagementTest`, we encounter the closing bracket, which means the scope of `main` ends and its portion in the stack begins to be deleted in LIFO order.
3. Now the stack is cleared and all the references are deleted from the stack as well. But the objects are still in the heap.
4. That is where the garbage collector's work comes in. The garbage collector deletes all the unreferenced objects from the heap.

The garbage collector runs periodically, and the JVM controls when to run it. We can also ask the JVM to run it using `System.gc()`, but this doesn't guarantee that GC will run, and that is why all of this is known as **automatic memory management**. The frequency of GC running is directly proportional to how much of the heap memory is currently full.

```java
public class GcRequestDemo {
    public static void main(String[] args) {
        Object o = new Object();
        o = null;              // no reference left, the object is now eligible for GC
        System.gc();           // only a request, the JVM may ignore it
        System.out.println("GC requested");
    }
}
```

## 3. Types of references

### Strong reference
- It is when a variable in the stack is referencing an object in heap memory.
- Till the time the reference exists, GC won't be able to delete the object from the heap memory.

```java
Person pobj = new Person();
```

Here `pobj` has a strong reference to a `Person` object in the heap memory, and till the time this reference exists, GC won't be able to delete the `Person` object from the heap.

### Weak reference
- In a weak reference also, the reference exists to an object in the heap, but as soon as GC runs the object is deleted from heap memory even if some variable is referencing this object from the stack.
- The variable in the stack will get `null` if it tries to access the object after the GC run.

```java
WeakReference<Person> weakPobj = new WeakReference<Person>(new Person());
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/09_Memory_Management_and_Garbage_Collector_Notes-03.png)

### Soft reference
- It is a type of weak reference, but the difference is that in this case the object will be deleted **only when there is a shortage of space in the heap**. So GC is allowed to delete a soft reference, but it will keep the object if sufficient space is there in the heap.

```java
import java.lang.ref.SoftReference;
import java.lang.ref.WeakReference;

public class ReferenceTypesDemo {
    static class Person { }

    public static void main(String[] args) {
        Person pobj = new Person();                                  // strong
        WeakReference<Person> weakPobj = new WeakReference<>(new Person());   // weak
        SoftReference<Person> softPobj = new SoftReference<>(new Person());   // soft

        System.gc();                                                 // request GC
        System.out.println(pobj != null);              // true, strong reference keeps it alive
        System.out.println(weakPobj.get());            // usually null after GC
        System.out.println(softPobj.get() != null);    // usually true, memory is not short
    }
}
```

### Changing a reference
A reference can be changed by pointing the variable to another object.

```java
Person obj1 = new Person();   // created new object
Person obj2 = new Person();   // created another object
obj1 = obj2;
```

Now `obj1` has a reference to the object of `obj2` in the heap, and when GC runs, the earlier object which `obj1` was referring to will be deleted.

**In simple words:** a strong reference is a firm grip, the object stays as long as you hold it. A weak reference is a loose grip, the next GC takes the object away. A soft reference is in between: the object is only taken away when memory is running low.

## 4. Heap memory in detail

Heap memory is divided into two parts: **Young generation** and **Old generation**. There is also one more part which is generally known as **Non-heap (Metaspace)**. Before Java 7 it was called PermGen, but now it is not used and it is used as Metaspace.

The young generation is further divided into 3 parts named **Eden**, **S0 (S zero)** and **S1**. S0 and S1 are known as **survivor spaces**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/09_Memory_Management_and_Garbage_Collector_Notes-04.png)

### How an object moves through the heap

- Whenever a new object is created, it goes to **Eden** first.
- Say we created 5 objects (O1, O2, O3, O4 and O5). They are created in Eden first.
- Now say the Garbage Collector runs and there is no reference to O2 and O5 in the heap space. The GC uses the **Mark and Sweep** algorithm: in **Mark**, GC marks the objects which no more have a reference, and then in **Sweep** it does 2 things:
  - First, removes the de-referenced objects (O2 and O5) from the memory.
  - Moves the rest of the survivor objects into one of the survivor spaces, i.e. S0 or S1, and adds an **age** to the objects.
- Now GC has run once. This whole process is called **minor GC**, as it happens very periodically and very fast.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/09_Memory_Management_and_Garbage_Collector_Notes-05.png)

Step by step, following the same example:

| Step | What happens | Eden | S0 | S1 | Old |
|---|---|---|---|---|---|
| 1 | O1 to O5 are created | O1 O2 O3 O4 O5 | | | |
| 2 | Minor GC; O2 and O5 have no reference, so they are deleted; survivors move to S0 with age 1 | empty | O1 (1), O3 (1), O4 (1) | | |
| 3 | O6 and O7 are created in Eden. GC runs again; O4 and O7 have no reference. GC marks and deletes O4 and O7, and moves O1, O3 and O6 (survivors) to S1 with their ages | empty | empty | O1 (2), O3 (2), O6 (1) | |
| 4 | O8 and O9 are created. The **threshold age is set to 3**, so objects with age 3 are promoted. GC runs; O3 and O8 have no more references, so they are deleted. O6 and O9 go to S0. O1 still has a reference and now has age 3, so it is **promoted** to the old generation | empty | O6 (2), O9 (1) | empty | O1 |

- So at one time Eden is completely free after GC, and one of the survivor spaces (S0 or S1) is free, and we put data **alternately** in S0 and S1, along with the respective age.
- **Promotion** means the objects with age 3 (the threshold) are moved to the Old generation.

### Old generation
In the old generation, the only difference is that here it is called **major GC**, because the GC in the old generation doesn't run too periodically. It runs less often compared to the young generation, and the objects in the old generation are kind of big objects that are used too frequently and might have a lot of references pointing to them.

### Metaspace
The metaspace contains:
- Class variables
- Class metadata (basically stores info about the class from which objects can be created)
- Constants

Prior to Java 8, there was a fixed space known as **PermGen** which used to store the data that is stored in metaspace, and since it was non-expandable, once it filled we would get an out-of-memory error. From Java 8, **Metaspace** is there, which is different from the heap and is **expandable**.

```java
// Run with:  java -Xms64m -Xmx256m -XX:MaxMetaspaceSize=128m -XX:+PrintGCDetails HeapInfoDemo   (on Java 8)
//            java -Xlog:gc HeapInfoDemo                                                         (on Java 9+)
public class HeapInfoDemo {
    public static void main(String[] args) {
        Runtime rt = Runtime.getRuntime();
        System.out.println("Max heap   (MB): " + rt.maxMemory() / (1024 * 1024));
        System.out.println("Total heap (MB): " + rt.totalMemory() / (1024 * 1024));
        System.out.println("Free heap  (MB): " + rt.freeMemory() / (1024 * 1024));
    }
}
```

## 5. Garbage collector algorithms

### Mark and Sweep
Already discussed above.

### Mark and Sweep with compact memory
Once the GC runs, the remaining objects are put in a **sequential memory block**, leaving another sequential block free to put objects.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/09_Memory_Management_and_Garbage_Collector_Notes-06.png)

So this is known as **mark and sweep with compaction**.

## 6. Versions of GC

| GC | How it works | Note |
|---|---|---|
| **1. Serial GC** | Only **one GC thread** is working, for both minor and major GC. | Disadvantage: because of the single thread, GC will be slower. GC is expensive since when GC work starts, **all application threads pause**. |
| **2. Parallel GC** | There are **parallel threads** running based on the CPU configuration, so GC works faster and the application threads are in a paused state for less time. | |
| **3. Concurrent Mark and Sweep (CMS)** | GC will try its best to run **concurrently** with the application threads, but there is no guarantee. **No memory compaction** happens. | |
| **4. G1 GC** | A better version of concurrent mark and sweep, in which GC tries not to stop / pause the application thread and **supports memory compaction** as well. | |

- Java 8 uses **Parallel GC** by default.
- In the latest Java versions using CMS and G1, there is a high chance that the pause time is minimal, thus increasing throughput and decreasing latency.

```
java -XX:+UseSerialGC   MyApp     # Serial GC
java -XX:+UseParallelGC MyApp     # Parallel GC
java -XX:+UseG1GC       MyApp     # G1 GC (default from Java 9)
java -Xlog:gc MyApp               # print GC activity (Java 9+)
```

**In simple words:** new objects start in Eden. A quick, frequent minor GC throws away the dead ones and moves the survivors between S0 and S1, counting their age. Objects that survive long enough (the age threshold) are promoted to the old generation, which is cleaned rarely by the slower major GC. Pick the GC that matches what you care about: Serial (simplest), Parallel (throughput), CMS and G1 (short pauses).

---

<!-- nav -->
⬅ [07–08 Methods and Constructors in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/07_08_Methods_and_Constructors_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [10–11 Classes and Generic Classes in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10_11_Classes_and_Generic_Classes_Notes.md) ➡
<!-- nav -->
