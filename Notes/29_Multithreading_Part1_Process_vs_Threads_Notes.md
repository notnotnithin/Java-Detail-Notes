# Multithreading – Part 1: Process vs Threads (Java #29)

<!-- nav -->
⬅ [28 Streams in Java 8](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [30 Multithreading – Part 2: Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/15GLro4BgRTIFFyMAarBuqO5K_R9C1_ie/view?usp=drive_link

## 1. Introduction: Process and Thread

Before understanding multithreading, first understand a **Thread** and a **Process**. One process can contain many threads.

### Process

- A process is **an instance of a program that is getting executed.**
- It has its **own resources** like memory, threads etc. The OS allocates these resources to the process when it is created.
- **Compilation** (`javac Test.java`): generates bytecode that can be executed by the JVM.
- **Execution** (`java Test`): at this point the JVM starts a **new process**. Here `Test` is the class which has the `public static void main(String args[])` method.

**How much memory does a process get?** While creating the process with the `java MainClassName` command, a new JVM instance gets created and we can tell how much heap memory needs to be allocated:

```
java -Xms256m -Xmx2g MainClassName
```

- `-Xms<size>`: sets the **initial heap size**. Above, 256 MB is allocated.
- `-Xmx<size>`: the **maximum heap size** the process can get. Above, 2 GB is allocated. If the process tries to allocate more memory, an `OutOfMemoryError` will occur.

### Thread

- A thread is known as a **lightweight process**, or the **smallest sequence of instructions that are executed by the CPU independently.**
- **One process can have multiple threads.**
- When a process is created, it starts with **1 thread**, and that initial thread is known as the **main thread**. From that we can create multiple threads to perform tasks concurrently.

```java
public class MultithreadingLearning {

    public static void main(String args[]) {
        System.out.println("Thread Name: " + Thread.currentThread().getName());
    }
}
// Output: Thread Name: main
```

**In simple words:** running `java Test` starts a process (one JVM). Inside it Java gives you one thread called `main`. Later you can start more threads, and they all live inside the same process.

## 2. What is inside a process? (memory layout)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/29_Multithreading_Part1_Process_vs_Threads_Notes-01.png)

Each process (JVM instance) has its own **code segment, data segment and heap**, and each thread inside it has its own **register, stack and counter**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/29_Multithreading_Part1_Process_vs_Threads_Notes-02.png)

(On the hardware side each CPU has registers and a cache, and all of them talk to the main memory, RAM.)

### Code segment
- Contains the **compiled BYTECODE** of the Java program.
- It is **read only**.
- All threads within the same process **share** the same code segment.

### Data segment
- Contains the **GLOBAL and STATIC variables**.
- All threads within the same process share the same data segment.
- Threads can read and modify the same data.
- **Synchronization is required** between multiple threads.

### Heap
- **Objects created at runtime using the `new` keyword** are allocated in the heap.
- The heap is **shared among all the threads of the same process** (but NOT across processes: say in Process 1 the address X8000 of the heap points to some location in physical memory, the same X8000 in Process 2 points to a different location).
- Threads can read and modify the heap data.
- **Synchronization is required** between multiple threads.

### Stack
- **Each thread has its own stack.**
- It manages method calls and local variables.

### Register
- When the JIT (Just-In-Time) compiler converts bytecode into native machine code, it uses registers to optimize the generated machine code.
- Also helps in **context switching**.
- **Each thread has its own register.**

### Counter
- Also known as the **Program Counter**: it points to the instruction which is getting executed.
- It increments after successful execution of the instruction.
- Each thread has its own counter.

All these are managed by the JVM.

| Shared by all threads of a process | Private to each thread |
|---|---|
| code segment, data segment (globals, statics), heap | stack, register, program counter |

## 3. Definition of multithreading

- It allows a program to **perform multiple tasks at the same time.**
- Multiple threads **share the same resources** such as memory space but can still **perform tasks independently.**

## 4. Benefits and challenges

**Benefits**
- Improved performance by task parallelism
- Responsiveness
- Resource sharing

**Challenges**
- Concurrency issues like **deadlock, data inconsistency** etc.
- Synchronization overhead
- Testing and debugging is difficult

A tiny demo of "same heap, own stack":

```java
public class SharedHeapDemo {
    static int sharedStatic = 0;                    // data segment: shared by all threads

    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> {
            int local = 0;                          // on this thread's own stack: not shared
            for (int i = 0; i < 1000; i++) {
                local++;
            }
            System.out.println(Thread.currentThread().getName() + " local = " + local);   // always 1000
            sharedStatic += local;                  // shared data: needs synchronization in real code
        };

        Thread t1 = new Thread(task, "T1");
        Thread t2 = new Thread(task, "T2");
        t1.start();
        t1.join();                                  // run one after the other here to avoid a race
        t2.start();
        t2.join();
        System.out.println("shared = " + sharedStatic);   // 2000
    }
}
```

**In simple words:** threads of one process are like people working in the same office. They share the same files (heap and static data), so they can step on each other's work. That is why synchronization is needed. But each person has their own desk notes (stack, register, counter) that nobody else touches.

---

<!-- nav -->
⬅ [28 Streams in Java 8](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [30 Multithreading – Part 2: Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md) ➡
<!-- nav -->
