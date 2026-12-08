# Multithreading – Part 3: Thread Joining (Java #31)

<!-- nav -->
⬅ [30 Multithreading – Part 2: Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [32 Multithreading – Part 4: Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32_Multithreading_Part4_Locks_and_Condition_Notes.md) ➡
<!-- nav -->

Source: https://notebook.zohopublic.in/public/notes/74tdob1b1f9bf584f44228974656f4d93519d

(Part 2, [30 Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md), ends with the producer–consumer assignment. The solution is below, first the other topics of this part.)

## 1. Why are `stop()`, `suspend()` and `resume()` deprecated?

- **`STOP`:** terminates the thread **abruptly**. **No lock is released, no resource clean up happens.**
- **`SUSPEND`:** puts the thread on hold (suspends it) temporarily. **No lock is released either.**
- **`RESUME`:** used to resume the execution of a suspended thread.

Both `suspend` and `resume` could lead to issues like **deadlock**. Let us see an example.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/31_Multithreading_Part3_Thread_Joining_Notes-01.png)

| Time | Main | Thread T1 | Thread T2 |
|---|---|---|---|
| t1 | start | created | created |
| t2 | creates T1 and T2 | | |
| t3 | starts T1 and T2 | acquires lock R1 | `sleep(1000)`, then tries to acquire lock R1 |
| later | T5 / another thread calls `T1.suspend()` | **suspended while holding R1** | waits for the lock to be released, forever |

T1 holds the lock `R1` and is suspended, so it can never release it. T2 waits for `R1`. Nobody can move: a **deadlock**. The same problem happens with `stop()`: the thread dies without releasing its locks and without cleaning up.

The safe way is cooperative: use `wait()` (which **releases the lock**) with `notify()`, or `sleep()` for time, and end a thread by letting its `run()` finish (with an interrupt flag if needed). In newer Java versions these methods are removed or throw `UnsupportedOperationException`.

## 2. JOIN

- When `join()` is invoked on a thread object, the **current thread is blocked and waits for that specific thread to finish.**
- It is helpful when we want to **coordinate between threads**, or to ensure we **complete a certain task before moving ahead.**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/31_Multithreading_Part3_Thread_Joining_Notes-02.png)

```java
Thread t1 = new Thread(() -> { /* task 1 */ });
Thread t2 = new Thread(() -> { /* task 2 */ });
t1.start();
t2.start();

t1.join();      // main waits here until T1 is finished
t2.join();      // then main waits for T2
System.out.println("main continues after both finished");
```

`join()` throws `InterruptedException`, and there is also `join(millis)` to wait for a limited time only.

**In simple words:** `t1.join()` means "main, stop here and come back only when T1 is done".

## 3. THREAD PRIORITY

- Priorities are integers ranging from **1 to 10**.
  - **1 → low** priority (`Thread.MIN_PRIORITY`)
  - **5 → default** (`Thread.NORM_PRIORITY`)
  - **10 → highest** priority (`Thread.MAX_PRIORITY`)
- Even if we set the thread priority while creating the thread, it is **not guaranteed to follow any specific order**. It is just a **hint to the thread scheduler** about which to execute next (but not a strict rule).
- When a **new thread is created, it inherits the priority of its parent thread.** For example Main (5) creates T1: T1 starts with priority 5.
- We can set a custom priority using **`setPriority(int priority)`**.

```java
Thread t1 = new Thread(() -> { });
t1.setPriority(10);                 // hint: T1 is more important
System.out.println(Thread.currentThread().getPriority());   // 5 for main
```

Example from the page: T1 = 5, T2 = 4, T3 = 10, T4 = 1. The scheduler will tend to pick T3 first, then T1, T2 and T4, but it may not.

## 4. DAEMON THREAD

A daemon thread is a background thread, something which runs **asynchronously** in the background and supports the other threads (like the garbage collector). The JVM **does not wait for daemon threads**: when all the normal (user) threads, including main, finish, the JVM exits and the daemon threads are stopped.

```java
Thread daemon = new Thread(() -> { while (true) { /* background work */ } });
daemon.setDaemon(true);      // must be called BEFORE start()
daemon.start();
```

## 5. Assignment: producer–consumer problem (solution)

**Question:** two threads, a producer and a consumer, share a common, fixed-size buffer as a queue. The producer's job is to generate data and put it into the buffer, while the consumer's job is to consume the data from the buffer. The problem is to make sure that **the producer won't produce data if the buffer is full, and the consumer won't consume data if the buffer is empty.**

The idea: the queue is the buffer. When it is full the producer calls `wait()`, when it is empty the consumer calls `wait()`, and each calls `notify()` after its own work to wake the other.

```java
import java.util.LinkedList;
import java.util.Queue;

public class ProducerConsumerLearning {

    public static void main(String args[]) {

        SharedResource sharedBuffer = new SharedResource(3);

        // creating producer thread using Lambda expression
        Thread producerThread = new Thread(() -> {
            try {
                for (int i = 1; i <= 6; i++) {
                    sharedBuffer.produce(i);
                }
            } catch (Exception e) {
                // handle exception here
            }
        });

        // creating consumer thread using Lambda expression
        Thread consumerThread = new Thread(() -> {
            try {
                for (int i = 1; i <= 6; i++) {
                    sharedBuffer.consume();
                }
            } catch (Exception e) {
                // handle exception here
            }
        });

        producerThread.start();
        consumerThread.start();
    }
}

class SharedResource {

    private Queue<Integer> sharedBuffer;
    private int bufferSize;

    public SharedResource(int bufferSize) {
        sharedBuffer = new LinkedList<>();
        this.bufferSize = bufferSize;
    }

    public synchronized void produce(int item) throws Exception {
        // If buffer is full, wait for the consumer to consume items
        while (sharedBuffer.size() == bufferSize) {
            System.out.println("Buffer is full, Producer is waiting for consumer");
            wait();
        }
        sharedBuffer.add(item);
        System.out.println("Produced: " + item);
        // Notify the consumer that there are items to consume now
        notify();
    }

    public synchronized int consume() throws Exception {
        // Buffer is empty, wait for the producer to produce items
        while (sharedBuffer.isEmpty()) {
            System.out.println("Buffer is empty, Consumer is waiting for producer");
            wait();
        }
        int item = sharedBuffer.poll();
        System.out.println("Consumed: " + item);
        // Notify the producer that there is space in the buffer now
        notify();
        return item;
    }
}
```

Output:

```
Produced: 1
Produced: 2
Produced: 3
Buffer is full, Producer is waiting for consumer
Consumed: 1
Consumed: 2
Consumed: 3
Buffer is empty, Consumer is waiting for producer
Produced: 4
Produced: 5
Produced: 6
Consumed: 4
Consumed: 5
Consumed: 6
```

The exact interleaving can differ between runs. `while` (not `if`) around `wait()` protects against spurious wake-ups, as seen in [30 Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md).

## 6. Runnable demo of join, priority and daemon

```java
public class Thr {
    public static void main(String[] args) throws Exception {
        Thread t1 = new Thread(() -> { sleep(300); System.out.println("T1 done"); });
        Thread t2 = new Thread(() -> { sleep(100); System.out.println("T2 done"); });
        t1.start(); t2.start();
        t1.join();                                   // main blocks until T1 finishes
        t2.join();
        System.out.println("main continues after both finished");

        System.out.println("main priority = " + Thread.currentThread().getPriority());   // 5
        Thread child = new Thread(() -> { });
        System.out.println("child inherits = " + child.getPriority());                    // 5
        child.setPriority(10);
        System.out.println("after setPriority = " + child.getPriority());                 // 10
        System.out.println(Thread.MIN_PRIORITY + " " + Thread.NORM_PRIORITY + " " + Thread.MAX_PRIORITY);

        Thread daemon = new Thread(() -> { while (true) { sleep(50); } });
        daemon.setDaemon(true);
        daemon.start();
        System.out.println("daemon? " + daemon.isDaemon() + ", JVM exits when main ends");
    }
    static void sleep(long ms) { try { Thread.sleep(ms); } catch (InterruptedException e) { } }
}
```

---

<!-- nav -->
⬅ [30 Multithreading – Part 2: Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [32 Multithreading – Part 4: Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32_Multithreading_Part4_Locks_and_Condition_Notes.md) ➡
<!-- nav -->
