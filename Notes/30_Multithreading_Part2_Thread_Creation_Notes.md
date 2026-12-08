# Multithreading – Part 2: Thread Creation (Java #30)

<!-- nav -->
⬅ [29 Multithreading – Part 1: Process vs Threads](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/29_Multithreading_Part1_Process_vs_Threads_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [31 Multithreading – Part 3: Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31_Multithreading_Part3_Thread_Joining_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1IA_6vfEvBopFBEH5ubOMPEC1I632KaMM/view?usp=drive_link

## 1. Thread creation ways

There are 2 ways to create a thread:
1. **Implementing the `Runnable` interface**
2. **Extending the `Thread` class**

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/30_Multithreading_Part2_Thread_Creation_Notes-01.png)

`Runnable` is an interface with one method `run()`. The `Thread` class itself implements `Runnable` and adds methods like `init()`, `run()`, `sleep()`, `start()`, `stop()`, `interrupt()` etc.

## 2. Way 1: implementing the `Runnable` interface

**Step 1: Create a Runnable object**
- Create a class that implements the `Runnable` interface.
- Implement the `run()` method to tell the task which the thread has to do.

```java
public class MultithreadingLearning implements Runnable {

    @Override
    public void run() {
        System.out.println("code executed by thread: " + Thread.currentThread().getName());
    }
}
```

**Step 2: Start the thread**
- Create an instance of the class that implements `Runnable`.
- Pass the Runnable object to the `Thread` constructor.
- Start the thread.

```java
public class Main {
    public static void main(String args[]) {

        System.out.println("Going inside main method: " + Thread.currentThread().getName());
        MultithreadingLearning runnableObj = new MultithreadingLearning();
        Thread thread = new Thread(runnableObj);
        thread.start();
        System.out.println("Finish main method: " + Thread.currentThread().getName());
    }
}
```

Output:

```
Going inside main method: main
Finish main method: main
code executed by thread: Thread-0
```

The main thread finished before the new thread printed. The two run independently, so the order of lines between threads is not fixed.

## 3. Way 2: extending the `Thread` class

**Step 1: Create a Thread subclass**
- Create a class that extends the `Thread` class.
- Override the `run()` method to tell the task which the thread has to do.

```java
public class MultithreadingLearning extends Thread {

    @Override
    public void run() {
        System.out.println("code executed by thread: " + Thread.currentThread().getName());
    }
}
```

**Step 2: Initiate and start the thread**
- Create an instance of the subclass.
- Call the `start()` method to begin the execution.

```java
public class Main {
    public static void main(String args[]) {

        System.out.println("Going inside main method: " + Thread.currentThread().getName());
        MultithreadingLearning myThread = new MultithreadingLearning();
        myThread.start();
        System.out.println("Finish main method: " + Thread.currentThread().getName());
    }
}
```

Output:

```
Going inside main method: main
Finish main method: main
code executed by thread: Thread-0
```

Calling `run()` directly does **not** start a new thread, it just runs the method in the current thread. Always call `start()`.

A third way is a lambda, since `Runnable` has a single method (a functional interface):

```java
Thread t = new Thread(() -> System.out.println("hello from " + Thread.currentThread().getName()));
t.start();
```

### Why do we have 2 ways to create threads?

- A class can **implement more than 1 interface**, but
- A class can **extend only 1 class.**

So if your class already extends something else, you cannot also extend `Thread`, and `implements Runnable` is the way. Implementing `Runnable` is also generally preferred since it separates the task (what to run) from the thread (how to run it).

## 4. Thread lifecycle

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/30_Multithreading_Part2_Thread_Creation_Notes-02.png)

(`stop()` is deprecated, but it is the call that can force a thread from any state straight to Terminated.)

| Lifecycle state | Description |
|---|---|
| **New** | The thread has been created but not started. It is just an object in memory. |
| **Runnable** | The thread is ready to run and is waiting for CPU time. |
| **Running** | The thread has the CPU and is executing its code. |
| **Blocked** | The runnable thread goes into the blocked state in different scenarios: **I/O** (like reading from a file or database), or **lock acquire** (the thread wants a lock on a resource which is locked by another thread, so it has to wait). It **releases all the MONITOR LOCKS**. |
| **Waiting** | The thread goes into this state when we call the `wait()` method, which makes it non-runnable. It goes back to runnable once we call `notify()` or `notifyAll()`. It **releases all the MONITOR LOCKS**. |
| **Timed Waiting** | The thread waits for a specific period of time and comes back to the runnable state after specific conditions are met, like `sleep()`, `join()`. It **does not release any MONITOR LOCKS**. |
| **Terminated** | The life of the thread is completed, it **cannot be started again**. |

```java
public class LifecycleDemo {
    public static void main(String[] args) throws InterruptedException {
        Thread t = new Thread(() -> {
            try { Thread.sleep(200); } catch (InterruptedException e) { }
        });
        System.out.println(t.getState());     // NEW
        t.start();
        System.out.println(t.getState());     // RUNNABLE
        Thread.sleep(50);
        System.out.println(t.getState());     // TIMED_WAITING (inside sleep)
        t.join();
        System.out.println(t.getState());     // TERMINATED
    }
}
```

## 5. Monitor lock

**MONITOR LOCK** helps to make sure that **only 1 thread goes inside a particular section of code** (a `synchronized` block or method). Every object has one monitor lock.

```java
public class MonitorLockExample {

    public synchronized void task1() {
        // do something
        try {
            System.out.println("inside task1");
            Thread.sleep(10000);
        } catch (Exception e) {
            // exception handling here
        }
    }

    public void task2() {
        System.out.println("task2, but before synchronized");
        synchronized (this) {
            System.out.println("task2, inside synchronized");
        }
    }

    public void task3() {
        System.out.println("task3");
    }

    public static void main(String args[]) {

        MonitorLockExample obj = new MonitorLockExample();

        Thread t1 = new Thread(() -> { obj.task1(); });
        Thread t2 = new Thread(() -> { obj.task2(); });
        Thread t3 = new Thread(() -> { obj.task3(); });

        t1.start();
        t2.start();
        t3.start();
    }
}
```

What happens:
- `t1` enters the synchronized `task1()`, takes the monitor lock of `obj` and sleeps for 10 seconds **while still holding the lock**.
- `t2` prints "task2, but before synchronized" (no lock is needed for that line), then has to **wait** to enter the `synchronized (this)` block, because `t1` holds the same lock. It is in the BLOCKED state.
- `t3` is not synchronized at all, so it prints "task3" immediately.
- After 10 seconds `t1` leaves, the lock is free and `t2` prints "task2, inside synchronized".

## 6. Example: wait() and notify() with a shared resource

```java
public class SharedResource {

    boolean itemAvailable = false;

    // synchronized puts the monitor lock
    public synchronized void addItem() {
        itemAvailable = true;
        System.out.println("Item added by: " + Thread.currentThread().getName()
                + " and invoking all threads which are waiting");
        notifyAll();
    }

    public synchronized void consumeItem() {
        System.out.println("ConsumeItem method invoked by: " + Thread.currentThread().getName());

        // using while loop to avoid "spurious wake-up", sometimes because of system noise
        while (!itemAvailable) {
            try {
                System.out.println("Thread " + Thread.currentThread().getName() + " is waiting now");
                wait();         // it releases the monitor lock
            } catch (Exception e) {
                // handle exception here
            }
        }
        System.out.println("Item Consumed by: " + Thread.currentThread().getName());
        itemAvailable = false;
    }
}

public class ProduceTask implements Runnable {

    SharedResource sharedResource;

    ProduceTask(SharedResource resource) {
        this.sharedResource = resource;
    }

    @Override
    public void run() {
        System.out.println("Producer thread: " + Thread.currentThread().getName());
        try {
            Thread.sleep(5000);
        } catch (Exception e) {
            // handle any exception here
        }
        sharedResource.addItem();
    }
}

public class ConsumeTask implements Runnable {

    SharedResource sharedResource;

    ConsumeTask(SharedResource resource) {
        this.sharedResource = resource;
    }

    @Override
    public void run() {
        System.out.println("Consumer thread: " + Thread.currentThread().getName());
        sharedResource.consumeItem();
    }
}

public class Main {
    public static void main(String args[]) {

        System.out.println("Main method start");

        SharedResource sharedResource = new SharedResource();

        // producer thread
        Thread producerThread = new Thread(new ProduceTask(sharedResource));
        // consumer thread
        Thread consumerThread = new Thread(new ConsumeTask(sharedResource));

        // threads are now in "RUNNABLE" state
        producerThread.start();
        consumerThread.start();

        System.out.println("Main method end");
    }
}
```

Instead of creating the `ProduceTask` and `ConsumeTask` classes you can use a lambda:

```java
Thread consumerThread = new Thread(() -> {
    System.out.println("Consumer Thread: " + Thread.currentThread().getName());
    sharedResource.consumeItem();
});
```

Flow: the consumer calls `consumeItem()`, finds no item, prints "waiting" and calls `wait()`, which **releases the monitor lock** and moves it to WAITING. Five seconds later the producer calls `addItem()`, sets the flag and calls `notifyAll()`. The consumer wakes up, re-checks the `while` condition (true now), and consumes the item.

- `wait()`, `notify()` and `notifyAll()` can only be called while holding the monitor lock (inside `synchronized`).
- The `while` loop (and not an `if`) around `wait()` protects against **spurious wake-ups**.

## 7. Assignment: the producer–consumer problem

**Question:** two threads, a producer and a consumer, share a common, **fixed-size buffer** as a queue. The producer's job is to generate data and put it into the buffer, while the consumer's job is to consume the data from the buffer. The problem is to make sure that **the producer won't produce data if the buffer is full, and the consumer won't consume data if the buffer is empty.**

One way to solve it with `wait()` and `notifyAll()`:

```java
import java.util.LinkedList;
import java.util.Queue;

public class ProducerConsumerDemo {

    static class Buffer {
        private final Queue<Integer> queue = new LinkedList<>();
        private final int capacity;

        Buffer(int capacity) { this.capacity = capacity; }

        public synchronized void produce(int value) throws InterruptedException {
            while (queue.size() == capacity) {         // buffer full: producer waits
                wait();
            }
            queue.add(value);
            System.out.println("Produced " + value);
            notifyAll();                               // wake the consumer
        }

        public synchronized int consume() throws InterruptedException {
            while (queue.isEmpty()) {                  // buffer empty: consumer waits
                wait();
            }
            int value = queue.poll();
            System.out.println("Consumed " + value);
            notifyAll();                               // wake the producer
            return value;
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Buffer buffer = new Buffer(3);

        Thread producer = new Thread(() -> {
            try {
                for (int i = 1; i <= 8; i++) buffer.produce(i);
            } catch (InterruptedException e) { }
        });
        Thread consumer = new Thread(() -> {
            try {
                for (int i = 1; i <= 8; i++) buffer.consume();
            } catch (InterruptedException e) { }
        });

        producer.start();
        consumer.start();
        producer.join();
        consumer.join();
    }
}
```

(Later notes show easier ways with `BlockingQueue` and the locks / condition API.)

**In simple words:** a thread is created from a `Runnable` (the task) either by passing it to `new Thread(...)` or by extending `Thread`. Always `start()` it. A thread moves between NEW, RUNNABLE, RUNNING, BLOCKED, WAITING, TIMED_WAITING and TERMINATED. `synchronized` gives one thread at a time the object's monitor lock, and `wait()` / `notify()` let threads hand over control: `wait()` releases the lock and sleeps, `notify()` wakes it up.

---

<!-- nav -->
⬅ [29 Multithreading – Part 1: Process vs Threads](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/29_Multithreading_Part1_Process_vs_Threads_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [31 Multithreading – Part 3: Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31_Multithreading_Part3_Thread_Joining_Notes.md) ➡
<!-- nav -->
