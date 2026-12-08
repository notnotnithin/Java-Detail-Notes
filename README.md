# Java – Detailed Notes

Detailed, topic-by-topic notes on Java - from OOPs fundamentals and JVM internals through collections, streams, multithreading, modern language features (Java 14–21) and file I/O.

Each note explains the concept, shows code examples, compares related ideas in tables, and ends sections with a plain-language **"In simple words"** summary. Many notes include diagrams.

## How to use these notes

- Start at the **[Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md)** and read in order, or jump to any topic below.
- Every note has **previous / next links** at the top, so you can read straight through.
- Note numbers follow the original numbering of the Java series; where one note covers several parts, its number reflects that (e.g. `22_23_24`).

## Repository layout

```
.
├── README.md
└── Notes/
    ├── 00_Java_Index.md      # full table of contents
    ├── NN_<Topic>_Notes.md   # one file per topic
    └── diagrams/             # PNG diagrams referenced by the notes
```

## Topics

### Core Java fundamentals

| # | Topic |
|---|---|
| 01 | [OOPs Concepts in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/01_OOPs_Concepts_Notes.md) |
| 02–03 | [How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02_03_How_Java_Program_Works_Notes.md) |
| 04–05 | [Primitive Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/04_05_Primitive_Data_Types_Notes.md) |
| 06 | [Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md) |
| 07–08 | [Methods and Constructors](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/07_08_Methods_and_Constructors_Notes.md) |
| 09 | [Memory Management and Garbage Collector](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/09_Memory_Management_and_Garbage_Collector_Notes.md) |
| 10–11 | [Classes and Generic Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10_11_Classes_and_Generic_Classes_Notes.md) |
| 12–13 | [Enum, POJO, Singleton and Immutable Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12_13_Enum_POJO_Singleton_Immutable_Notes.md) |
| 14–15 | [Interfaces in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/14_15_Interfaces_Notes.md) |
| 16 | [Functional Interface and Lambda Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16_Functional_Interface_and_Lambda_Notes.md) |
| 17 | [Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17_Java_Reflection_Notes.md) |
| 18 | [Annotations](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/18_Annotations_Notes.md) |
| 19 | [Exception Handling](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/19_Exception_Handling_Notes.md) |
| 20 | [Operators](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20_Operators_Notes.md) |
| 21 | [Control Flow Statements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md) |

### Collections and Streams

| # | Topic |
|---|---|
| 22–24 | [Collections Framework – Parts 1, 2 and 3](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md) |
| 25–27 | [HashMap, LinkedHashMap, TreeMap and Set](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/25_26_27_HashMap_LinkedHashMap_Set_Notes.md) |
| 28 | [Streams in Java 8](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md) |

### Multithreading and Concurrency

| # | Topic |
|---|---|
| 29 | [Part 1: Process vs Threads](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/29_Multithreading_Part1_Process_vs_Threads_Notes.md) |
| 30 | [Part 2: Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30_Multithreading_Part2_Thread_Creation_Notes.md) |
| 31 | [Part 3: Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31_Multithreading_Part3_Thread_Joining_Notes.md) |
| 32 | [Part 4: Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32_Multithreading_Part4_Locks_and_Condition_Notes.md) |
| 33 | [Part 5: Lock-Free Concurrency (CAS)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/33_Multithreading_Part5_Lock_Free_Concurrency_Notes.md) |
| 34 | [Part 6: Thread Pools and ThreadPoolExecutor](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/34_Multithreading_Part6_ThreadPools_Notes.md) |
| 35 | [Part 7: Future, Callable and CompletableFuture](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/35_Multithreading_Part7_CompletableFuture_Notes.md) |
| 36 | [Part 8: Fork-Join Pool and the Executors Pools](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/36_Multithreading_Part8_ForkJoin_Pool_Notes.md) |
| 37 | [Part 9: Shutdown and Scheduled ThreadPool](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/37_Multithreading_Part9_Scheduled_ThreadPool_Notes.md) |
| 38 | [ThreadLocal and Virtual Thread vs Platform Thread](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38_Virtual_Thread_vs_Normal_Thread_Notes.md) |

### Tooling and Modern Java (8 → 21)

| # | Topic |
|---|---|
| 39 | [Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md) |
| 40 | [Java 21: SequencedCollection, SequencedSet and SequencedMap](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40_Sequenced_Collection_Notes.md) |
| 41 | [Java 17: Sealed Classes and Interfaces](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md) |
| 42 | [Java 14: Switch Expression and Enhancements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md) |
| 43 | [Java 16: Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md) |
| 44 | [Java 21: Pattern Matching for Switch](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/44_Pattern_Matching_Switch_Notes.md) |
| 45 | [Java 16: Records](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/45_Records_Notes.md) |
| 46 | [Java 15: Text Blocks](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/46_Text_Blocks_Notes.md) |
| 47 | [Optionals (Java 8–11)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/47_Optionals_Notes.md) |

### File Handling and I/O

| # | Topic |
|---|---|
| 48 | [Traditional File Handling via Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/48_Traditional_File_Handling_Notes.md) |
| 49 | [Java NIO (File IO) – Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/49_NIO_Part1_Notes.md) |
| 50–51 | [Java NIO – Parts 2 and 3: Buffer and FileChannel](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/50_51_NIO_Part2_3_Notes.md) |

## Suggested learning path

1. **Foundations** — 01 → 21 (OOPs, JVM, data types, classes, interfaces, exceptions).
2. **Collections & Streams** — 22 → 28.
3. **Concurrency** — 29 → 38, read in order; each part builds on the previous one.
4. **Modern Java & I/O** — 39 → 51, in any order.
