# ThreadLocal and Virtual Thread vs Platform Thread (Java #38)

<!-- nav -->
⬅ [37 Multithreading – Part 9: Shutdown and Scheduled ThreadPool](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/37_Multithreading_Part9_Scheduled_ThreadPool_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [39 Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1hw87Y-up_1wvZL4lRLgv4T2b3k5K8zhZ/view?usp=drive_link

## 1. ThreadLocal

`ThreadLocal` gives **each thread its own copy of a variable**. One `ThreadLocal` object is enough, every thread sees only its own value.

```java
public class Main {
    public static void main(String args[]) {

        ThreadLocal<String> threadLocalObj = new ThreadLocal<>();
        threadLocalObj.set(Thread.currentThread().getName());

        Thread thread1 = new Thread(() -> {
            threadLocalObj.set(Thread.currentThread().getName());
            System.out.println("Thread 1: " + threadLocalObj.get());   // Thread-0
        });
        thread1.start();

        System.out.println("Main thread: " + threadLocalObj.get());    // main
    }
}
```

The main thread prints `main`, thread1 prints its own name. Neither overwrites the other.

### Clean up with `remove()` when using a thread pool

Pool threads are **reused**. If a task sets a value and never removes it, the next task that runs on the same thread can see that old value.

Without cleanup:

```java
ThreadLocal<String> threadLocalObj = new ThreadLocal<>();
ExecutorService poolObj = Executors.newFixedThreadPool(5);

poolObj.submit(() -> {
    threadLocalObj.set(Thread.currentThread().getName());
});

for (int i = 1; i < 15; i++) {
    poolObj.submit(() -> {
        System.out.println(threadLocalObj.get());
    });
}
// Output: mostly null, but a few lines print "pool-1-thread-1":
// the thread that ran the first task still holds its value (stale data)
```

With cleanup:

```java
poolObj.submit(() -> {
    threadLocalObj.set(Thread.currentThread().getName());
    // my work completed, now clean up
    threadLocalObj.remove();
});
// Output: null for every line
```

**In simple words:** a `ThreadLocal` is a private locker per thread. In a pool, the threads live on, so always empty the locker (`remove()`) when your task is done.

## 2. Virtual Thread vs Platform Thread

**Motto of virtual threads: get higher throughput, not lower latency.**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/38_Virtual_Thread_vs_Normal_Thread_Notes-01.png)

### Normal thread (platform thread)

```java
Thread t1 = new Thread(() -> { /* task */ });
t1.start();
```

- When `start()` is called, the JVM makes a **system call** and a **native OS thread** is created. Each platform thread is mapped **1 to 1** to an OS thread.
- Each OS thread has its own stack and counters.
- Example: a thread makes a **DB call that takes 4 seconds**. During those 4 seconds the thread only waits, but the OS thread behind it is still held and **wasted**.

**Disadvantages of platform threads**

1. **They are slow to create.** Thread creation takes time (that is why we use a thread pool, e.g. a pool of 100 threads).
2. **Blocking wastes the OS thread** and OS threads are limited, so only a limited number of requests can wait at the same time.

### Virtual thread (JDK 19 preview, final in JDK 21)

- A virtual thread is managed by the **JVM**, not the OS.
- Many virtual threads (VT) run on top of **a small number of OS threads** (called carrier threads).
- When a virtual thread **blocks** (for example waiting for a DB response) it is **unmounted** from its OS thread, which is then free to run another virtual thread. When the response arrives, the virtual thread is mounted again on some free OS thread.
- Creating a virtual thread is cheap, so you can have thousands or millions of them.

### How to create them

```java
// way 1
Thread th1 = Thread.ofVirtual().start(RunnableTask);

// way 2: one new virtual thread per task
ExecutorService myExecutorObj = Executors.newVirtualThreadPerTaskExecutor();
myExecutorObj.submit(RunnableTask);
```

### Runnable demo

```java
import java.util.concurrent.*;
import java.util.stream.IntStream;

public class VirtualDemo {
    public static void main(String[] args) throws Exception {

        Thread vt = Thread.ofVirtual().start(() ->
                System.out.println("virtual? " + Thread.currentThread().isVirtual()));   // true
        vt.join();

        long begin = System.currentTimeMillis();
        try (ExecutorService ex = Executors.newVirtualThreadPerTaskExecutor()) {
            IntStream.range(0, 10_000).forEach(i -> ex.submit(() -> {
                Thread.sleep(1000);          // simulates a blocking call
                return i;
            }));
        }                                    // close() waits for all tasks
        System.out.println("10,000 tasks in ms: " + (System.currentTimeMillis() - begin));   // about 1 to 2 seconds
    }
}
```

With 10,000 platform threads this would be slow and heavy. With virtual threads, all 10,000 sleeps overlap on a few carriers.

| | Platform thread | Virtual thread |
|---|---|---|
| Managed by | OS | JVM |
| Mapping | 1 : 1 with an OS thread | many : few |
| Creation cost | high | very low |
| Blocking call | holds the OS thread | unmounts, frees the OS thread |
| Best for | CPU heavy work | many tasks that mostly wait (I/O, DB, HTTP) |

**In simple words:** a platform thread is a full-time employee who stands idle while waiting for a phone reply. A virtual thread is a sticky note: when its job is blocked it is put aside, and the employee (OS thread) picks up another note. This gives higher throughput (more jobs finished per second), but a single job is not faster.

---

<!-- nav -->
⬅ [37 Multithreading – Part 9: Shutdown and Scheduled ThreadPool](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/37_Multithreading_Part9_Scheduled_ThreadPool_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [39 Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md) ➡
<!-- nav -->
