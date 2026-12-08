# Multithreading – Part 7: Future, Callable and CompletableFuture (Java #35)

<!-- nav -->
⬅ [34 Multithreading – Part 6: Thread Pools and ThreadPoolExecutor](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/34_Multithreading_Part6_ThreadPools_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [36 Multithreading – Part 8: Fork-Join Pool and the Executors Pools](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/36_Multithreading_Part8_ForkJoin_Pool_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/16AgWyZ0WwisQUHw4eGwOsOQDOgbO2DO5/view?usp=drive_link

## 1. The problem: how does the caller know what happened to the task?

```java
public static void main(String args[]) {

    ThreadPoolExecutor poolExecutor = new ThreadPoolExecutor(1, 1, 1, TimeUnit.HOURS,
            new ArrayBlockingQueue<>(10),
            Executors.defaultThreadFactory(), new ThreadPoolExecutor.AbortPolicy());

    // new thread will be created and it will perform the task
    poolExecutor.submit(() -> {
        System.out.println("this is the task, which thread will execute");
    });

    // main thread will continue processing
}
```

A new thread (say thread1) is created here. Now, **what if the caller wants to know the status of thread1**, whether it is completed or failed etc.? That is what `Future` is for.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/35_Multithreading_Part7_CompletableFuture_Notes-01.png)

## 2. Future

- An interface which **represents the result of an async task.**
- It allows you to check if:
  - the computation is complete
  - get the result
  - take care of an exception, if any, etc.

```java
public static void main(String args[]) {

    ThreadPoolExecutor poolExecutor = new ThreadPoolExecutor(1, 1, 1, TimeUnit.HOURS,
            new ArrayBlockingQueue<>(10),
            Executors.defaultThreadFactory(), new ThreadPoolExecutor.AbortPolicy());

    // new thread will be created and it will perform the task
    Future<?> futureObj = poolExecutor.submit(() -> {
        System.out.println("this is the task, which thread will execute");
    });

    // caller is checking the status of the thread it created
    System.out.println(futureObj.isDone());
}
```

### Methods of the `Future` interface

| # | Method | Purpose |
|---|---|---|
| 1 | `boolean cancel(boolean mayInterruptIfRunning)` | Attempts to cancel the execution of the task. Returns false if the task cannot be cancelled (typically because the task already completed), true otherwise. |
| 2 | `boolean isCancelled()` | Returns true if the task was cancelled before it got completed. |
| 3 | `boolean isDone()` | Returns true if this task completed. Completion may be due to normal termination, an exception, or cancellation. In all of these cases this method returns true. |
| 4 | `V get()` | Waits if required for the completion of the task. After the task completed, retrieves the result if available. |
| 5 | `V get(long timeout, TimeUnit unit)` | Waits if required, for at most the given timeout period. Throws `TimeoutException` if the timeout period finished and the task is not yet completed. |

### Example

```java
public static void main(String args[]) {

    ThreadPoolExecutor poolExecutor = new ThreadPoolExecutor(1, 1, 1, TimeUnit.HOURS,
            new ArrayBlockingQueue<>(10),
            Executors.defaultThreadFactory(), new ThreadPoolExecutor.AbortPolicy());

    Future<?> futureObj = poolExecutor.submit(() -> {
        try {
            Thread.sleep(7000);
            System.out.println("this is the task, which thread will execute");
        } catch (Exception e) {
        }
    });

    System.out.println("is Done: " + futureObj.isDone());          // false: the task is still sleeping
    try {
        futureObj.get(2, TimeUnit.SECONDS);                         // waits at most 2 seconds
    } catch (TimeoutException e) {
        System.out.println("TimeoutException happened");           // the task needs 7 seconds
    } catch (Exception e) {
    }

    try {
        futureObj.get();                                            // waits until the task is really done
    } catch (Exception e) {
    }

    System.out.println("is Done: " + futureObj.isDone());          // true
    System.out.println("is Cancelled: " + futureObj.isCancelled());   // false
}
```

Output:

```
is Done: false
TimeoutException happened
this is the task, which thread will execute
is Done: true
is Cancelled: false
```

**In simple words:** `submit()` gives back a `Future`, a ticket for the result. `isDone()` asks "ready yet?", `get()` waits and collects the result, `get(timeout)` waits only so long, and `cancel()` tries to stop it.

## 3. Callable

- `Callable` represents the task which needs to be executed, **just like `Runnable`**.
- But the difference is:
  - `Runnable` does **not** have any return type.
  - `Callable` has the capability to **return a value** (and it can throw a checked exception).

| Runnable | Callable |
|---|---|
| `@FunctionalInterface public interface Runnable { public abstract void run(); }` | `@FunctionalInterface public interface Callable<V> { V call() throws Exception; }` |

### Example: three ways to submit and read results

```java
public static void main(String args[]) {

    ThreadPoolExecutor poolExecutor = new ThreadPoolExecutor(3, 3, 1, TimeUnit.HOURS,
            new ArrayBlockingQueue<>(10), Executors.defaultThreadFactory(),
            new ThreadPoolExecutor.AbortPolicy());

    // UseCase1: Runnable, no result
    Future<?> futureObject1 = poolExecutor.submit(() -> {
        System.out.println("Task1 with Runnable");
    });

    try {
        Object object = futureObject1.get();
        System.out.println(object == null);           // true: a Runnable gives no result
    } catch (Exception e) {
    }

    // UseCase2: Runnable plus a pre-made result object
    List<Integer> output = new ArrayList<>();
    Future<List<Integer>> futureObject2 = poolExecutor.submit(() -> {
        output.add(100);
        System.out.println("Task2 with Runnable and Return object");
    }, output);

    try {
        List<Integer> outputFromFutureObject2 = futureObject2.get();
        System.out.println(outputFromFutureObject2.get(0));       // 100
    } catch (Exception e) {
    }

    // UseCase3: Callable, which returns a value
    Future<List<Integer>> futureObject3 = poolExecutor.submit(() -> {
        System.out.println("Task3 with Callable");
        List<Integer> listObj = new ArrayList<>();
        listObj.add(200);
        return listObj;
    });

    try {
        List<Integer> outputFromFutureObject3 = futureObject3.get();
        System.out.println(outputFromFutureObject3.get(0));       // 200
    } catch (Exception e) {
    }
}
```

- **Use case 1:** the lambda has no `return`, so it is a `Runnable`. `get()` returns `null`.
- **Use case 2:** `submit(Runnable, T result)`: runs the Runnable, and `get()` hands back the `output` object you passed in.
- **Use case 3:** the lambda returns a value, so Java treats it as a `Callable`. `get()` returns that value.

## 4. CompletableFuture

- Introduced in **Java 8**.
- To help in **async programming**.
- We can consider it an **advanced version of `Future`**, which provides additional capabilities like **chaining**.

### 4.1 `CompletableFuture.supplyAsync`

```java
public static <T> CompletableFuture<T> supplyAsync(Supplier<T> supplier)
public static <T> CompletableFuture<T> supplyAsync(Supplier<T> supplier, Executor executor)
```

- The `supplyAsync` method **initiates an async operation.**
- The `supplier` is **executed asynchronously in a separate thread.**
- If we want more control over threads, we can **pass an Executor** to the method.
- By default it uses the **shared Fork-Join pool** executor, which dynamically adjusts its pool size based on the processors.

```java
public class CompletableFutureExample {

    public static void main(String args[]) {

        try {
            ThreadPoolExecutor poolExecutor = new ThreadPoolExecutor(1, 1, 1,
                    TimeUnit.HOURS, new ArrayBlockingQueue<>(10),
                    Executors.defaultThreadFactory(), new ThreadPoolExecutor.AbortPolicy());

            CompletableFuture<String> asyncTask1 = CompletableFuture.supplyAsync(() -> {
                // this is the task which needs to be completed by the thread
                return "task completed";
            }, poolExecutor);

            System.out.println(asyncTask1.get());       // task completed

        } catch (Exception e) {
        }
    }
}
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/35_Multithreading_Part7_CompletableFuture_Notes-02.png)

### 4.2 `thenApply` and `thenApplyAsync`

- **Apply a function to the result of the previous async computation.**
- **Return a new `CompletableFuture` object.**

```java
CompletableFuture<String> asyncTask1 = CompletableFuture.supplyAsync(() -> {
    // task which the thread needs to execute
    return "Concept and ";
}, poolExecutor).thenApply((String val) -> {
    // functionality which can work on the result of the previous async task
    return val + "Coding";
});
// asyncTask1.get() is "Concept and Coding"
```

**`thenApply`:**
- It is a **synchronous** execution.
- It uses the **same thread which completed the previous async task.**

**`thenApplyAsync`:**
- It is an **asynchronous** execution.
- It uses a **different thread** (from the Fork-Join pool, if we do not provide the executor in the method) to complete this function.
- If multiple `thenApplyAsync` are used, **ordering cannot be guaranteed**, they will run concurrently.

```java
CompletableFuture<String> asyncTask1 = CompletableFuture.supplyAsync(() -> {
    System.out.println("Thread Name which runs 'supplyAsync': " + Thread.currentThread().getName());
    return "Concept and ";
}, poolExecutor).thenApplyAsync((String val) -> {
    System.out.println("Thread Name which runs 'thenApply': " + Thread.currentThread().getName());
    return val + "Coding";
});

System.out.println("Thread Name for 'after CF': " + Thread.currentThread().getName());
```

Output:

```
Thread Name which runs 'supplyAsync': pool-1-thread-1
Thread Name for 'after CF': main
Thread Name which runs 'thenApply': ForkJoinPool.commonPool-worker-9
```

Three different threads are involved: the pool thread for `supplyAsync`, the `main` thread that just carried on, and a Fork-Join worker for `thenApplyAsync`.

### 4.3 `thenCompose` and `thenComposeAsync`

- **Chain together dependent async operations.**
- That means when the next async operation **depends on the result of the previous async one**, we can tie them together.
- For async tasks, we can bring some **ordering** using this.

```java
CompletableFuture<String> asyncTask1 = CompletableFuture
        .supplyAsync(() -> {
            System.out.println("Thread Name which runs 'supplyAsync': " + Thread.currentThread().getName());
            return "Concept and ";
        }, poolExecutor)
        .thenCompose((String val) -> {
            return CompletableFuture.supplyAsync(() -> {
                System.out.println("Thread Name which runs 'thenCompose': " + Thread.currentThread().getName());
                return val + "Coding";
            });
        });
```

`thenApply` takes a function that returns a **plain value**. `thenCompose` takes a function that returns **another CompletableFuture** and flattens it (like `map` vs `flatMap`).

### 4.4 `thenAccept` and `thenAcceptAsync`

- Generally the **end stage** in the chain of async operations.
- It **does not return anything** (the result is `CompletableFuture<Void>`).

```java
CompletableFuture<Void> asyncTask1 = CompletableFuture
        .supplyAsync(() -> {
            System.out.println("Thread Name which runs 'supplyAsync': " + Thread.currentThread().getName());
            return "Concept and ";
        }, poolExecutor)
        .thenAccept((String val) -> System.out.println("All stages completed"));
```

### 4.5 `thenCombine` and `thenCombineAsync`

- Used to **combine the result of 2 independent futures.**

```java
CompletableFuture<Integer> asyncTask1 = CompletableFuture
        .supplyAsync(() -> {
            return 10;
        }, poolExecutor);

CompletableFuture<String> asyncTask2 = CompletableFuture
        .supplyAsync(() -> {
            return "k ";
        }, poolExecutor);

CompletableFuture<String> combinedFutureObj =
        asyncTask1.thenCombine(asyncTask2, (Integer val1, String val2) -> val1 + val2);
// combinedFutureObj.get() is "10k "
```

## 5. A complete runnable example

```java
import java.util.concurrent.*;

public class CompletableFutureDemo {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(2);

        // Future with Callable
        Future<Integer> f = pool.submit(() -> 6 * 7);
        System.out.println("future result: " + f.get());                       // 42

        // CompletableFuture chain
        CompletableFuture<String> cf = CompletableFuture
                .supplyAsync(() -> "Concept and ", pool)
                .thenApply(val -> val + "Coding");
        System.out.println(cf.get());                                         // Concept and Coding

        // thenCompose: next async step depends on the previous result
        CompletableFuture<String> composed = CompletableFuture
                .supplyAsync(() -> "Concept and ", pool)
                .thenCompose(val -> CompletableFuture.supplyAsync(() -> val + "Coding", pool));
        System.out.println(composed.get());

        // thenCombine: merge two independent futures
        CompletableFuture<Integer> a = CompletableFuture.supplyAsync(() -> 10, pool);
        CompletableFuture<String> b = CompletableFuture.supplyAsync(() -> "k", pool);
        System.out.println(a.thenCombine(b, (x, y) -> x + y).get());          // 10k

        // thenAccept: end of the chain
        CompletableFuture<Void> end = CompletableFuture
                .supplyAsync(() -> "done", pool)
                .thenAccept(v -> System.out.println("All stages completed: " + v));
        end.get();

        pool.shutdown();
    }
}
```

| Method | Takes | Returns | Use it to |
|---|---|---|---|
| `supplyAsync` | `Supplier` | `CompletableFuture<T>` | start an async task that gives a value |
| `thenApply` | `Function` | `CompletableFuture<R>` | transform the previous result |
| `thenCompose` | `Function` returning a `CompletableFuture` | `CompletableFuture<R>` | chain a dependent async step |
| `thenAccept` | `Consumer` | `CompletableFuture<Void>` | consume the result at the end |
| `thenCombine` | another future + `BiFunction` | `CompletableFuture<R>` | merge two independent results |

The `...Async` version of each method runs the step on another thread, the plain version reuses the thread that finished the previous step.

---

<!-- nav -->
⬅ [34 Multithreading – Part 6: Thread Pools and ThreadPoolExecutor](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/34_Multithreading_Part6_ThreadPools_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [36 Multithreading – Part 8: Fork-Join Pool and the Executors Pools](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/36_Multithreading_Part8_ForkJoin_Pool_Notes.md) ➡
<!-- nav -->
