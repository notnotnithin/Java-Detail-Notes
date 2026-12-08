# Multithreading – Part 9: Shutdown and Scheduled ThreadPool (Java #37)

<!-- nav -->
⬅ [36 Multithreading – Part 8: Fork-Join Pool and the Executors Pools](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/36_Multithreading_Part8_ForkJoin_Pool_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [38 ThreadLocal and Virtual Thread vs Platform Thread](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38_Virtual_Thread_vs_Normal_Thread_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1vZZU-zUBxp603rRsZOmxottQYsA-W443/view?usp=drive_link

## 1. Shutting down an executor

| Method | What it does |
|---|---|
| `shutdown()` | Orderly shutdown. **No new tasks are accepted**, tasks already submitted continue. |
| `awaitTermination(timeout, unit)` | Optional, used **after** `shutdown()`. Blocks the caller for up to the timeout. Returns `true` if the executor terminated in time, else `false`. |
| `shutdownNow()` | Best-effort attempt to **interrupt running tasks** and halt waiting tasks. Returns the **list of tasks that were waiting** to be executed. |

### Scenario 1: submit after shutdown

```java
ExecutorService pool = Executors.newFixedThreadPool(2);
pool.shutdown();
pool.submit(() -> System.out.println("hi"));   // throws RejectedExecutionException
```

### Scenario 2: shutdown does not affect already submitted tasks

```java
ExecutorService pool = Executors.newFixedThreadPool(2);
pool.submit(() -> {
    try { Thread.sleep(5000); } catch (Exception e) { }
    System.out.println("task done");
});
pool.shutdown();
System.out.println("Main thread unblocked and finished processing");   // printed immediately
// "task done" still prints 5 seconds later
```

`shutdown()` does not block. Main continues at once, and the submitted task still completes.

### Scenario 3: awaitTermination

```java
ExecutorService pool = Executors.newFixedThreadPool(2);
pool.submit(() -> {
    try { Thread.sleep(6000); } catch (Exception e) { }
});
pool.shutdown();
boolean done = pool.awaitTermination(3, TimeUnit.SECONDS);
System.out.println("terminated in time? " + done);     // false, the task needs 6 s
```

### shutdownNow

```java
List<Runnable> waiting = pool.shutdownNow();   // interrupts running tasks, returns the ones not started
```

**In simple words:** `shutdown()` = "close the shop to new customers, serve those inside". `awaitTermination` = "wait here until the shop is empty, or give up after N seconds". `shutdownNow()` = "everyone out now".

## 2. ScheduledThreadPoolExecutor

Runs tasks **after a delay** or **repeatedly**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/37_Multithreading_Part9_Scheduled_ThreadPool_Notes-01.png)

| Method | Meaning |
|---|---|
| `schedule(Runnable/Callable, delay, unit)` | Runs the task **one time** after the delay. |
| `scheduleAtFixedRate(command, initialDelay, period, unit)` | Runs every `period`, measured **start to start**. Can be cancelled with `cancel(true)`. If a run takes longer than the period, the next run waits in the queue. |
| `scheduleWithFixedDelay(command, initialDelay, delay, unit)` | The `delay` counter starts **after the previous task completes**. |

### Example

```java
import java.util.concurrent.*;

public class ScheduledDemo {
    public static void main(String[] args) throws Exception {

        ScheduledThreadPoolExecutor pool = new ScheduledThreadPoolExecutor(15);

        Future<?> scheduledObj = pool.scheduleAtFixedRate(() -> {
            System.out.println("Hello from " + Thread.currentThread().getName());
            try { Thread.sleep(10000); } catch (Exception e) { }
        }, 5, 5, TimeUnit.SECONDS);

        Thread.sleep(20000);
        scheduledObj.cancel(true);       // stop the repeating task
        pool.shutdown();
    }
}
```

Here the first run starts after 5 s. The task takes 10 s, which is longer than the 5 s period, so the next run starts as soon as the previous one ends. After 20 s the main thread cancels it.

A simple one-time and fixed-delay version:

```java
ScheduledExecutorService s = Executors.newScheduledThreadPool(2);

s.schedule(() -> System.out.println("once, after 1 s"), 1, TimeUnit.SECONDS);

s.scheduleWithFixedDelay(() -> System.out.println("tick"), 0, 1, TimeUnit.SECONDS);
// next tick starts 1 s after the previous one FINISHED

Thread.sleep(3500);
s.shutdown();
```

**In simple words:** fixed rate is like a train timetable (every 5 minutes no matter what). Fixed delay is "rest for 5 minutes after each lap".

---

<!-- nav -->
⬅ [36 Multithreading – Part 8: Fork-Join Pool and the Executors Pools](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/36_Multithreading_Part8_ForkJoin_Pool_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [38 ThreadLocal and Virtual Thread vs Platform Thread](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38_Virtual_Thread_vs_Normal_Thread_Notes.md) ➡
<!-- nav -->
