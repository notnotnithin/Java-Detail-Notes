# Multithreading – Part 6: Thread Pools and ThreadPoolExecutor (Java #34)

<!-- nav -->
⬅ [33 Multithreading – Part 5: Lock Free Concurrency (CAS)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/33_Multithreading_Part5_Lock_Free_Concurrency_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [35 Multithreading – Part 7: Future, Callable and CompletableFuture](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/35_Multithreading_Part7_CompletableFuture_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1KYoFTnEGJl2dmkIYNdYd4YHoHolWEK-d/view?usp=drive_link

## 1. What is a ThreadPool?

- It is a **collection of threads (aka workers)** which are available to perform the submitted tasks.
- Once a task is completed, the worker thread **goes back to the thread pool and waits for a new task** to be assigned.
- That means **threads can be reused**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/34_Multithreading_Part6_ThreadPools_Notes-01.png)

**In simple words:** instead of hiring a new worker for every job and sending them away afterwards, you keep a fixed team. Jobs wait in a queue, any free worker takes the next one.

## 2. Advantages of a thread pool

- **Thread creation time can be saved.**
  - When each thread is created, space is allocated to it (stack, heap, program counter etc.) and this takes time.
  - With a thread pool, this is avoided by reusing the thread.
- **Overhead of managing the thread lifecycle can be removed.**
  - A thread has different states like Running, Waiting, Terminated etc., and managing thread state adds complexity.
  - The thread pool abstracts this management away.
- **Increased performance.**
  - More threads means more **context switching** time. With control over thread creation, excess context switching can be avoided.

## 3. Executor framework (`java.util.concurrent`)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/34_Multithreading_Part6_ThreadPools_Notes-02.png)

- `Executor` (interface) → `ExecutorService` (interface).
- `ExecutorService` is implemented by **`ThreadPoolExecutor`** and **`ForkJoinPool`**.
- `ExecutorService` is extended by `ScheduledExecutorService` (interface), which is implemented by `ScheduledThreadPoolExecutor`.

## 4. ThreadPoolExecutor

It helps to **create a customizable ThreadPool.**

```java
public ThreadPoolExecutor(
        int corePoolSize,
        int maximumPoolSize,
        long keepAliveTime,
        TimeUnit unit,
        BlockingQueue<Runnable> workQueue,
        ThreadFactory threadFactory,
        RejectedExecutionHandler handler)
```

### The parameters

**corePoolSize**
The number of threads that are initially created and kept in the pool, **even if they are idle**.

**allowCoreThreadTimeOut**
If this property is set to `true` (by default it is `false`), idle threads (even core ones) are kept alive only till the time specified by `keepAliveTime`.

**keepAliveTime**
Threads which are idle get terminated after this time.

**maxPoolSize (maximumPoolSize)**
The maximum number of threads allowed in the pool. If the number of threads == `corePoolSize` **and the queue is also full**, then new threads are created (until it is less than `maxPoolSize`).

Excess threads remain in the pool until the pool is shut down, or, if `allowCoreThreadTimeOut` is set to true, the excess threads get terminated after remaining idle for `keepAliveTime`.

**TimeUnit**
The time unit for the `keepAliveTime`, whether Millisecond, Second, Hours etc.

**BlockingQueue**
The queue used to **hold tasks before they get picked by a worker thread.**
- **Bounded queue:** a queue with a **FIXED capacity**, like `ArrayBlockingQueue`.
- **Unbounded queue:** a queue with **NO fixed capacity**, like `LinkedBlockingQueue`.

**ThreadFactory**
A factory for creating new threads. `ThreadPoolExecutor` uses this to create new threads. It gives us an interface:
- to give a custom thread name
- to give a custom thread priority
- to set the thread daemon flag etc.

**RejectedExecutionHandler**
The handler for tasks that **cannot be accepted** by the thread pool. Generally logging logic can be put here, for debugging purposes. Built-in policies:

| Policy | Behaviour |
|---|---|
| `new ThreadPoolExecutor.AbortPolicy` | Throws `RejectedExecutionException` |
| `new ThreadPoolExecutor.CallerRunsPolicy` | Executes the rejected task in the **caller thread** (the thread that attempted to submit the task) |
| `new ThreadPoolExecutor.DiscardPolicy` | Silently discards the rejected task, without throwing any exception |
| `new ThreadPoolExecutor.DiscardOldestPolicy` | Discards the oldest task in the queue, to accommodate the new task |

### How a new task is handled

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/34_Multithreading_Part6_ThreadPools_Notes-03.png)

1. If fewer than `corePoolSize` threads are running, a **new thread** is started for the task.
2. Otherwise the task goes into the **queue**.
3. If the queue is **full** and the thread count is below `maximumPoolSize`, an **extra thread** is started.
4. If the queue is full and the maximum is reached, the task is **rejected** (handed to the `RejectedExecutionHandler`).

## 5. Example

```java
import java.util.concurrent.*;

public class Main {

    public static void main(String args[]) {

        ThreadPoolExecutor poolExecutor = new ThreadPoolExecutor(2, 5, 1,
                TimeUnit.HOURS, new ArrayBlockingQueue<>(10), new CustomThreadFactor(),
                new CustomRejectedHandler());

        poolExecutor.allowCoreThreadTimeOut(true);

        // submit task
        for (int i = 0; i < 25; i++) {
            poolExecutor.submit(() -> {
                try {
                    Thread.sleep(5000);
                    System.out.println("Thread name:" + Thread.currentThread().getName());
                } catch (Exception e) {
                }
            });
        }

        poolExecutor.shutdown();
    }
}

class CustomRejectedHandler implements RejectedExecutionHandler {

    @Override
    public void rejectedExecution(Runnable r, ThreadPoolExecutor executor) {
        // logging
        System.out.println("Task denied:" + r.toString());
    }
}

class CustomThreadFactor implements ThreadFactory {

    @Override
    public Thread newThread(Runnable r) {

        Thread th = new Thread(r);
        return th;
    }
}
```

What happens with `core = 2, max = 5, queue capacity = 10` and 25 tasks submitted at once:
- Tasks 1 and 2 start the 2 core threads.
- Tasks 3 to 12 (10 tasks) wait in the queue.
- The queue is now full, so tasks 13, 14 and 15 start 3 extra threads (total 5 = max).
- Tasks 16 to 25 (10 tasks) find the queue full and the max reached, so they are **rejected**: "Task denied: ..." is printed 10 times.
- After 5 seconds the 5 running tasks finish and the 10 queued tasks get picked up by the workers.

`shutdown()` stops accepting new tasks but lets the queued ones finish.

A runnable version that prints only the counts:

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class PoolDemo {
    public static void main(String[] args) throws InterruptedException {
        AtomicInteger rejected = new AtomicInteger();
        AtomicInteger done = new AtomicInteger();

        ThreadPoolExecutor pool = new ThreadPoolExecutor(2, 5, 1, TimeUnit.HOURS,
                new ArrayBlockingQueue<>(10),
                Executors.defaultThreadFactory(),
                (r, ex) -> rejected.incrementAndGet());      // custom RejectedExecutionHandler as a lambda

        for (int i = 0; i < 25; i++) {
            pool.submit(() -> {
                try { Thread.sleep(200); } catch (InterruptedException e) { }
                done.incrementAndGet();
            });
        }
        System.out.println("pool size now: " + pool.getPoolSize());       // 5
        System.out.println("queued: " + pool.getQueue().size());          // 10
        System.out.println("rejected: " + rejected.get());                // 10

        pool.shutdown();
        pool.awaitTermination(5, TimeUnit.SECONDS);
        System.out.println("completed: " + done.get());                   // 15
    }
}
```

## 6. Interview question

**Why have you taken corePoolSize as 2, why not 10 or 15 or another number, what is the logic?**

Generally the ThreadPool min and max size depend on various factors like:
- CPU cores
- JVM memory
- Task nature (CPU intensive or I/O intensive)
- Concurrency requirement (want high, medium or low concurrency)
- Memory required to process a request
- Throughput etc.

And it is an **iterative process** to update the min and max values based on monitoring.

**Formula to find the number of threads:**

```
Max no. of threads = No. of CPU cores * (1 + Request waiting time / Processing time)
```

Example: No. of CPU cores = 4, request waiting time = 10 ms, processing time = 100 ms.

```
Max no. of threads = 4 * (1 + 10 / 100) = 4 * 1.1 = 4.4  ≈ 4 threads
```

(A CPU-bound task with little waiting needs about as many threads as cores. A task that waits a lot, for example on I/O, can use many more threads, as the waiting ratio grows.)

But this formula does **not consider memory** yet, which needs to be considered too (each thread has its own stack).

## 7. Ready-made pools: the `Executors` class

You rarely write the full constructor. `Executors` builds common pools:

```java
ExecutorService fixed  = Executors.newFixedThreadPool(4);       // 4 threads, unbounded queue
ExecutorService cached = Executors.newCachedThreadPool();       // creates threads as needed, reuses idle ones
ExecutorService single = Executors.newSingleThreadExecutor();   // exactly one worker, tasks run in order
ScheduledExecutorService sched = Executors.newScheduledThreadPool(2);   // for delayed / periodic tasks

fixed.submit(() -> System.out.println("hello from " + Thread.currentThread().getName()));
fixed.shutdown();
```

**In simple words:** `corePoolSize` = permanent workers. The queue holds waiting jobs. Only when the queue is full does the pool hire extra workers up to `maximumPoolSize`. If even that is not enough, the `RejectedExecutionHandler` decides what to do with the extra job.

---

<!-- nav -->
⬅ [33 Multithreading – Part 5: Lock Free Concurrency (CAS)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/33_Multithreading_Part5_Lock_Free_Concurrency_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [35 Multithreading – Part 7: Future, Callable and CompletableFuture](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/35_Multithreading_Part7_CompletableFuture_Notes.md) ➡
<!-- nav -->
