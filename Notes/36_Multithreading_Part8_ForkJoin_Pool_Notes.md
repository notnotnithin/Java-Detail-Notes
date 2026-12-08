# Multithreading – Part 8: Fork-Join Pool and the Executors Pools (Java #36)

<!-- nav -->
⬅ [35 Multithreading – Part 7: Future, Callable and CompletableFuture](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/35_Multithreading_Part7_CompletableFuture_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [37 Multithreading – Part 9: Shutdown and Scheduled ThreadPool](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/37_Multithreading_Part9_Scheduled_ThreadPool_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1KKf8vPtl6sOi085sRr-QpQd-WGNnE4VI/view

## 1. Ready-made pools from `Executors`

### newFixedThreadPool

- Min threads = max threads (fixed number).
- **Unbounded queue**, idle threads stay alive.
- Use it when you know the exact number of async tasks.
- **Disadvantage:** limited concurrency under heavy load.

### newCachedThreadPool

- Min threads = 0, max threads = `Integer.MAX_VALUE`.
- Blocking queue of **size 0**, idle threads die after 60 seconds.
- Good for a burst of short tasks.
- **Disadvantage:** can create a huge number of threads and use a lot of memory.

### newSingleThreadExecutor

- Min = 1, max = 1, unbounded queue.
- Tasks run **one after the other** (sequentially), no concurrency.

| Pool | Core / Max | Queue | Best for |
|---|---|---|---|
| Fixed | n / n | unbounded | known number of tasks |
| Cached | 0 / MAX_VALUE | size 0 (hand-off) | many short bursts |
| Single | 1 / 1 | unbounded | strict ordering |

```java
import java.util.concurrent.*;

public class ExecutorsDemo {
    public static void main(String[] args) throws Exception {
        ExecutorService fixed  = Executors.newFixedThreadPool(2);
        ExecutorService cached = Executors.newCachedThreadPool();
        ExecutorService single = Executors.newSingleThreadExecutor();

        for (int i = 1; i <= 3; i++) {
            int id = i;
            single.submit(() -> System.out.println("single runs task " + id
                    + " on " + Thread.currentThread().getName()));   // always the same thread, in order
        }
        fixed.submit(() -> System.out.println("fixed: " + Thread.currentThread().getName()));
        cached.submit(() -> System.out.println("cached: " + Thread.currentThread().getName()));

        fixed.shutdown(); cached.shutdown(); single.shutdown();
        single.awaitTermination(2, TimeUnit.SECONDS);
    }
}
```

## 2. Work stealing: the Fork-Join pool

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/36_Multithreading_Part8_ForkJoin_Pool_Notes-01.png)

- The number of threads is decided from the **available processors**.
- There is one **submission queue**, and **every thread has its own work-stealing deque**.
- When a thread becomes idle and its own deque is empty, it **steals** a task from another thread's deque.
- Tasks are written by extending **`RecursiveTask<T>`** (returns a result) or **`RecursiveAction`** (returns nothing).
- You get a pool using `Executors.newWorkStealingPool()` or `ForkJoinPool.commonPool()`.

**In simple words:** a big job is cut into smaller jobs. Each worker keeps its own pile. A worker that finishes early does not sit idle, it takes jobs from the back of a busy worker's pile, so all CPU cores stay busy.

## 3. Example: sum of 0 to 100 by divide and conquer

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/36_Multithreading_Part8_ForkJoin_Pool_Notes-02.png)

```java
import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.Future;
import java.util.concurrent.RecursiveTask;

public class ComputeSumTask extends RecursiveTask<Integer> {

    int start;
    int end;

    public ComputeSumTask(int start, int end) {
        this.start = start;
        this.end = end;
    }

    @Override
    protected Integer compute() {

        if (end - start <= 4) {                  // small enough: compute directly
            int totalSum = 0;
            for (int i = start; i <= end; i++) {
                totalSum += i;
            }
            return totalSum;
        } else {                                 // too big: split in 2 halves
            int mid = (start + end) / 2;

            ComputeSumTask leftTask  = new ComputeSumTask(start, mid);
            ComputeSumTask rightTask = new ComputeSumTask(mid + 1, end);

            leftTask.fork();                     // run asynchronously
            rightTask.fork();

            int leftResult  = leftTask.join();   // wait for the results
            int rightResult = rightTask.join();

            return leftResult + rightResult;
        }
    }

    public static void main(String[] args) throws Exception {
        ForkJoinPool pool = ForkJoinPool.commonPool();
        Future<Integer> future = pool.submit(new ComputeSumTask(0, 100));
        System.out.println("Sum: " + future.get());      // 5050
    }
}
```

- `fork()` = hand the sub-task to the pool to run asynchronously.
- `join()` = wait for that sub-task and get its result.
- The **threshold** (here 4) stops the splitting. Too small a threshold creates too many tiny tasks.

**In simple words:** `RecursiveTask` is "split until small, solve the small ones, add the answers up on the way back".

---

<!-- nav -->
⬅ [35 Multithreading – Part 7: Future, Callable and CompletableFuture](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/35_Multithreading_Part7_CompletableFuture_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [37 Multithreading – Part 9: Shutdown and Scheduled ThreadPool](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/37_Multithreading_Part9_Scheduled_ThreadPool_Notes.md) ➡
<!-- nav -->
