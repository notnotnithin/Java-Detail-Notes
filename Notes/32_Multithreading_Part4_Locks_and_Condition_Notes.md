# Multithreading – Part 4: Locks and Condition (Java #32)

<!-- nav -->
⬅ [31 Multithreading – Part 3: Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31_Multithreading_Part3_Thread_Joining_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [33 Multithreading – Part 5: Lock Free Concurrency (CAS)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/33_Multithreading_Part5_Lock_Free_Concurrency_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1LOjJ_lMzOhF2ebY6aiXf2i5voqSM_0sv/view?usp=drive_link

(Part 3, Thread Joining, is in [31 Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31_Multithreading_Part3_Thread_Joining_Notes.md).)

Locks in `java.util.concurrent`: `ReentrantLock`, `ReadWriteLock`, `StampedLock`, `Semaphore`, and `Condition`.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/32_Multithreading_Part4_Locks_and_Condition_Notes-01.png)

**In simple words:** `synchronized` is the automatic, built-in lock. These classes are the manual version: you call `lock()` yourself and you **must** call `unlock()` in a `finally` block, but in return you get extra features (read/write locks, optimistic reads, limited permits, several wait queues).

## 1. ReentrantLock

Only one thread can hold the lock at a time. "Reentrant" means the thread that already holds the lock can lock it again without blocking itself.

```java
import java.util.concurrent.locks.ReentrantLock;

public class SharedResource {

    boolean isAvailable = false;
    ReentrantLock lock = new ReentrantLock();

    public void producer() {

        try {
            lock.lock();
            System.out.println("Lock acquired by: " + Thread.currentThread().getName());
            isAvailable = true;
            Thread.sleep(4000);
        } catch (Exception e) {
            // handle exception
        } finally {
            lock.unlock();
            System.out.println("Lock release by: " + Thread.currentThread().getName());
        }
    }
}

public class Main {
    public static void main(String args[]) {

        SharedResource resource = new SharedResource();
        Thread th1 = new Thread(() -> {
            resource.producer();
        });

        Thread th2 = new Thread(() -> {
            resource.producer();
        });

        th1.start();
        th2.start();
    }
}
```

Both threads call `producer()` on the **same** `resource`. `th1` takes the lock, sleeps 4 seconds, releases it. Only then `th2` gets the lock. Output (names may swap):

```
Lock acquired by: Thread-0
Lock release by: Thread-0
Lock acquired by: Thread-1
Lock release by: Thread-1
```

Always `unlock()` in `finally`, otherwise an exception would leave the lock held forever.

## 2. ReadWriteLock

- **ReadLock:** more than 1 thread can acquire the read lock at the same time.
- **WriteLock:** only 1 thread can acquire the write lock (and then nobody can read).

```java
import java.util.concurrent.locks.ReadWriteLock;
import java.util.concurrent.locks.ReentrantReadWriteLock;

public class SharedResource {

    boolean isAvailable = false;

    public void producer(ReadWriteLock lock) {
        try {
            lock.readLock().lock();
            System.out.println("Read Lock acquired by: " + Thread.currentThread().getName());
            isAvailable = true;
            Thread.sleep(8000);
        } catch (Exception e) {
        } finally {
            lock.readLock().unlock();
            System.out.println("Read Lock release by: " + Thread.currentThread().getName());
        }
    }

    public void consume(ReadWriteLock lock) {
        try {
            lock.writeLock().lock();
            System.out.println("Write Lock acquired by: " + Thread.currentThread().getName());
            isAvailable = false;
        } catch (Exception e) {
        } finally {
            lock.writeLock().unlock();
            System.out.println("Write Lock release by: " + Thread.currentThread().getName());
        }
    }
}

public class Main {
    public static void main(String args[]) {

        SharedResource resource = new SharedResource();
        ReadWriteLock lock = new ReentrantReadWriteLock();

        Thread th1 = new Thread(() -> {
            resource.producer(lock);
        });

        Thread th2 = new Thread(() -> {
            resource.producer(lock);
        });

        SharedResource resource1 = new SharedResource();
        Thread th3 = new Thread(() -> {
            resource1.consume(lock);
        });

        th1.start();
        th2.start();
        th3.start();
    }
}
```

`th1` and `th2` both take the **read** lock together (both print "Read Lock acquired" straight away and both hold it for 8 seconds). `th3` wants the **write** lock on the same `lock` object, so it has to wait until both readers release.

| Held lock \ requested | Read | Write |
|---|---|---|
| Read lock held | allowed (shared) | wait |
| Write lock held | wait | wait |

## 3. StampedLock

**1. Supports Read/Write lock functionality like ReadWriteLock.** Each lock call returns a **stamp** (a long) which you pass back to unlock.

```java
import java.util.concurrent.locks.StampedLock;

public class SharedResource {

    boolean isAvailable = false;
    StampedLock lock = new StampedLock();

    public void producer() {
        long stamp = lock.readLock();
        try {
            System.out.println("Read Lock acquired by: " + Thread.currentThread().getName());
            isAvailable = true;
            Thread.sleep(6000);
        } catch (Exception e) {
        } finally {
            lock.unlockRead(stamp);
            System.out.println("Read Lock release by: " + Thread.currentThread().getName());
        }
    }

    public void consume() {
        long stamp = lock.writeLock();
        try {
            System.out.println("Write Lock acquired by: " + Thread.currentThread().getName());
            isAvailable = false;
        } catch (Exception e) {
        } finally {
            lock.unlockWrite(stamp);
            System.out.println("Write Lock release by: " + Thread.currentThread().getName());
        }
    }
}

public class Main {
    public static void main(String args[]) {

        SharedResource resource = new SharedResource();

        Thread th1 = new Thread(() -> { resource.producer(); });
        Thread th2 = new Thread(() -> { resource.producer(); });
        Thread th3 = new Thread(() -> { resource.consume(); });

        th1.start();
        th2.start();
        th3.start();
    }
}
```

**2. Supports Optimistic Lock functionality too.** An optimistic read takes **no real lock**. You read, do your work, and then **validate** the stamp to see whether a write happened in between. If it did, you roll back.

```java
public class SharedResource {
    int a = 10;
    StampedLock lock = new StampedLock();

    public void producer() {
        long stamp = lock.tryOptimisticRead();
        try {
            System.out.println("Taken optimistic lock");
            a = 11;
            Thread.sleep(6000);
            if (lock.validate(stamp)) {
                System.out.println("updated a value successfully");
            } else {
                System.out.println("rollback of work");
                a = 10;                 // rollback
            }
        } catch (Exception e) {
        }
    }

    public void consumer() {
        long stamp = lock.writeLock();
        System.out.println("write lock acquired by : " + Thread.currentThread().getName());

        try {
            System.out.println("performing work");
            a = 9;
        } finally {
            lock.unlockWrite(stamp);
            System.out.println("write lock released by : " + Thread.currentThread().getName());
        }
    }
}

public class Main {
    public static void main(String args[]) {

        SharedResource resource = new SharedResource();

        Thread th1 = new Thread(() -> { resource.producer(); });
        Thread th2 = new Thread(() -> { resource.consumer(); });

        th1.start();
        th2.start();
    }
}
```

Here `th1` starts an optimistic read and sleeps 6 seconds. Meanwhile `th2` takes the write lock and changes `a`. When `th1` wakes and calls `validate(stamp)`, it returns **false** (a write happened), so it prints "rollback of work" and puts the value back.

**In simple words:** a read lock says "nobody may change this while I read". An optimistic read says "I will just read and check afterwards if somebody changed it", which is faster when writes are rare.

## 4. Semaphore lock

A `Semaphore` has a number of **permits**. A thread must `acquire()` a permit to enter and `release()` it when done. With 2 permits, at most **2 threads** can be inside at once.

```java
import java.util.concurrent.Semaphore;

public class SharedResource {

    boolean isAvailable = false;
    Semaphore lock = new Semaphore(2);          // permits: 2

    public void producer() {

        try {
            lock.acquire();
            System.out.println("Lock acquired by: " + Thread.currentThread().getName());
            isAvailable = true;
            Thread.sleep(4000);
        } catch (Exception e) {
        } finally {
            lock.release();
            System.out.println("Lock release by: " + Thread.currentThread().getName());
        }
    }
}

public class Main {
    public static void main(String args[]) {

        SharedResource resource = new SharedResource();
        Thread th1 = new Thread(() -> { resource.producer(); });
        Thread th2 = new Thread(() -> { resource.producer(); });
        Thread th3 = new Thread(() -> { resource.producer(); });
        Thread th4 = new Thread(() -> { resource.producer(); });

        th1.start();
        th2.start();
        th3.start();
        th4.start();
    }
}
```

Four threads, 2 permits: two threads get in immediately, the other two wait about 4 seconds until a permit is released. A semaphore with 1 permit behaves like a plain lock.

## 5. Condition

A `Condition` belongs to a `Lock` and replaces `wait()` / `notify()`:

- `await()` = `wait()`
- `signal()` = `notify()` (and `signalAll()` = `notifyAll()`)

The big advantage: one lock can have **several Condition objects**, so you can wake exactly the threads waiting for a specific reason (for example "buffer not full" and "buffer not empty") instead of waking everyone.

```java
import java.util.LinkedList;
import java.util.Queue;
import java.util.concurrent.locks.Condition;
import java.util.concurrent.locks.ReentrantLock;

public class ConditionDemo {

    static class Buffer {
        private final Queue<Integer> queue = new LinkedList<>();
        private final int capacity = 2;
        private final ReentrantLock lock = new ReentrantLock();
        private final Condition notFull = lock.newCondition();
        private final Condition notEmpty = lock.newCondition();

        void produce(int v) throws InterruptedException {
            lock.lock();
            try {
                while (queue.size() == capacity) {
                    notFull.await();            // like wait(), releases the lock
                }
                queue.add(v);
                System.out.println("Produced " + v);
                notEmpty.signal();              // like notify(), wakes a consumer only
            } finally {
                lock.unlock();
            }
        }

        int consume() throws InterruptedException {
            lock.lock();
            try {
                while (queue.isEmpty()) {
                    notEmpty.await();
                }
                int v = queue.poll();
                System.out.println("Consumed " + v);
                notFull.signal();               // wakes a producer only
                return v;
            } finally {
                lock.unlock();
            }
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Buffer b = new Buffer();
        Thread p = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) b.produce(i); } catch (InterruptedException e) { }
        });
        Thread c = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) b.consume(); } catch (InterruptedException e) { }
        });
        p.start();
        c.start();
        p.join();
        c.join();
    }
}
```

| Tool | Use it when |
|---|---|
| `synchronized` | simple mutual exclusion, no extra features needed |
| `ReentrantLock` | you need `tryLock`, timeouts, fairness, or several Conditions |
| `ReadWriteLock` | many reads and few writes |
| `StampedLock` | many reads, few writes, and you want optimistic reads for speed |
| `Semaphore` | limit how many threads use something at once (connection pool, rate limit) |
| `Condition` | threads must wait for a specific state, with separate wait queues |

---

<!-- nav -->
⬅ [31 Multithreading – Part 3: Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31_Multithreading_Part3_Thread_Joining_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [33 Multithreading – Part 5: Lock Free Concurrency (CAS)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/33_Multithreading_Part5_Lock_Free_Concurrency_Notes.md) ➡
<!-- nav -->
