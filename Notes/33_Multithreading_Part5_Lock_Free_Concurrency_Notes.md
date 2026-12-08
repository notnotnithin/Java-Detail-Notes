# Multithreading – Part 5: Lock Free Concurrency (CAS) (Java #33)

<!-- nav -->
⬅ [32 Multithreading – Part 4: Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32_Multithreading_Part4_Locks_and_Condition_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [34 Multithreading – Part 6: Thread Pools and ThreadPoolExecutor](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/34_Multithreading_Part6_ThreadPools_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1Zx662N0AwNu2gha5QDn8Ga4D_sxPjxn0/view?usp=drive_link

## 1. Two ways to achieve concurrency

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/33_Multithreading_Part5_Lock_Free_Concurrency_Notes-01.png)

- **Lock based mechanism:** `synchronized`, `ReentrantLock`, `StampedLock`, `ReadWriteLock`, `Semaphore` (see [32 Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32_Multithreading_Part4_Locks_and_Condition_Notes.md)).
- **Lock free mechanism:** the **CAS operation (Compare-and-Swap)**, used by `AtomicInteger`, `AtomicBoolean`, `AtomicLong`, `AtomicReference`.

## 2. Lock free mechanism: CAS (Compare and Swap)

It uses the CAS technique:
- It is a **low level operation**.
- It is **atomic**.
- All modern processors support it (it is a single CPU instruction).

**It involves 3 main parameters:**
- **Memory location:** the location where the variable is stored.
- **Expected value:** the value which should be present at the memory.
  - The **ABA problem** is solved using a version or timestamp.
- **New value:** the value to be written to the memory, if the current value matches the expected value.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/33_Multithreading_Part5_Lock_Free_Concurrency_Notes-02.png)

In pseudo code, in one indivisible step:

```
if (value at memory location == expected value) {
    value at memory location = new value;
    return true;          // success
} else {
    return false;         // somebody else changed it, caller usually retries
}
```

**ABA problem:** a value changes A → B → A. A CAS thread sees "A, same as expected" and thinks nothing changed, although it did. It is solved by adding a version (or timestamp) next to the value, for example with `AtomicStampedReference`.

**In simple words:** instead of locking the door before changing something, a thread says "if it is still what I last saw, change it, otherwise tell me and I will look again". No thread ever waits blocked, they just retry.

## 3. Atomic variables

**What ATOMIC means:** single, or "all or nothing".

### The problem: `counter++` is not atomic

```java
public class SharedResource {
    int counter;

    public void increment() {
        counter++;
    }

    public int get() {
        return counter;
    }
}

public class Main {
    public static void main(String[] args) {

        SharedResource resource = new SharedResource();
        for (int i = 0; i < 400; i++) {
            resource.increment();
        }
        System.out.println(resource.get());
    }
}
// Output: 400   (single thread: correct)
```

With 2 threads, each doing 200 increments:

```java
public class Main {
    public static void main(String[] args) {

        SharedResource resource = new SharedResource();

        Thread t1 = new Thread(() -> {
            for (int i = 0; i < 200; i++) {
                resource.increment();
            }
        });

        Thread t2 = new Thread(() -> {
            for (int i = 0; i < 200; i++) {
                resource.increment();
            }
        });

        t1.start();
        t2.start();

        try {
            t1.join();
            t2.join();
        } catch (Exception e) {
        }

        System.out.println(resource.get());
    }
}
// Output: 371   (expected 400, the answer is wrong and different on every run)
```

`counter++` looks like one step but is really 3: **read** the value, **add 1**, **write** it back. Two threads can read the same old value and both write the same new value, so one increment is lost (a race condition).

## 4. Two solutions

1. Using a lock like `synchronized`
2. Using a lock free operation like `AtomicInteger`

### Solution 1: using a lock like synchronized

```java
public class SharedResource {
    int counter;

    public synchronized void increment() {
        counter++;
    }

    public int get() {
        return counter;
    }
}
// Output with 2 threads: 400
```

### Solution 2: using a lock free operation like AtomicInteger

```java
import java.util.concurrent.atomic.AtomicInteger;

public class SharedResource {

    AtomicInteger counter = new AtomicInteger(0);

    public void increment() {
        counter.incrementAndGet();
    }

    public int get() {
        return counter.get();
    }
}
// Output with 2 threads: 400
```

`incrementAndGet()` is done with CAS inside: read the current value, try to compare-and-swap it to value + 1, and retry if another thread got there first. No lock, no blocking.

A runnable comparison:

```java
import java.util.concurrent.atomic.AtomicInteger;

public class AtomicDemo {

    static int plain = 0;
    static int synced = 0;
    static final AtomicInteger atomic = new AtomicInteger(0);

    static synchronized void incSynced() { synced++; }

    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> {
            for (int i = 0; i < 100000; i++) {
                plain++;                    // not safe
                incSynced();                // safe, uses a lock
                atomic.incrementAndGet();   // safe, lock free (CAS)
            }
        };

        Thread t1 = new Thread(task);
        Thread t2 = new Thread(task);
        t1.start(); t2.start();
        t1.join(); t2.join();

        System.out.println("plain  = " + plain + "   (usually less than 200000)");
        System.out.println("synced = " + synced);          // 200000
        System.out.println("atomic = " + atomic.get());    // 200000
    }
}
```

Other atomic classes: `AtomicBoolean`, `AtomicLong`, `AtomicReference<T>` and methods like `get()`, `set()`, `compareAndSet(expected, new)`, `getAndIncrement()`, `updateAndGet(fn)`.

```java
AtomicInteger a = new AtomicInteger(5);
System.out.println(a.compareAndSet(5, 10));   // true: it was 5, now 10
System.out.println(a.compareAndSet(5, 20));   // false: it is 10 now, not 5
System.out.println(a.get());                  // 10
```

## 5. Concurrent collections

Every normal collection has a thread safe counterpart. This table shows which one to use and what it uses internally (the hierarchy is in [22–24 Collections Framework](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md)):

| Collection | Concurrent collection | Uses (lock) |
|---|---|---|
| `PriorityQueue` | `PriorityBlockingQueue` | `ReentrantLock` |
| `LinkedList` | `ConcurrentLinkedDeque` | Compare-and-swap operation |
| `ArrayDeque` | `ConcurrentLinkedDeque` | Compare-and-swap operation |
| `ArrayList` | `CopyOnWriteArrayList` | `ReentrantLock` |
| `HashSet` | `newKeySet` method inside `ConcurrentHashMap` | Synchronized |
| `TreeSet` | `Collections.synchronizedSortedSet` | Synchronized |
| `LinkedHashSet` | `Collections.synchronizedSet` | Synchronized |
| `Queue` interface | `ConcurrentLinkedQueue` | Compare-and-swap operation |

(For maps: `ConcurrentHashMap` replaces `HashMap`/`HashTable`, `Collections.synchronizedMap(...)` wraps `LinkedHashMap`, and `ConcurrentSkipListMap` is the concurrent sorted map.)

```java
import java.util.*;
import java.util.concurrent.*;

public class ConcurrentCollectionsDemo {
    public static void main(String[] args) {
        Queue<Integer> q = new ConcurrentLinkedQueue<>();         // CAS based
        q.add(1); q.add(2);
        System.out.println(q.poll());                             // 1

        List<Integer> list = new CopyOnWriteArrayList<>();        // lock based, copy on every write
        list.add(1); list.add(2);
        for (int v : list) {
            list.add(99);                                         // safe: iterating over a snapshot, no ConcurrentModificationException
        }
        System.out.println(list.size());                          // 4

        Set<Integer> set = ConcurrentHashMap.newKeySet();
        set.add(5); set.add(5);
        System.out.println(set);                                  // [5]
    }
}
```

| | Lock based | Lock free (CAS) |
|---|---|---|
| Blocks threads? | Yes, others wait | No, threads retry |
| Deadlock possible? | Yes | No |
| Good for | long critical sections, many variables together | single variables / small updates under low-to-medium contention |

---

<!-- nav -->
⬅ [32 Multithreading – Part 4: Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32_Multithreading_Part4_Locks_and_Condition_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [34 Multithreading – Part 6: Thread Pools and ThreadPoolExecutor](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/34_Multithreading_Part6_ThreadPools_Notes.md) ➡
<!-- nav -->
