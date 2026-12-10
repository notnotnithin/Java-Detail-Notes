# Java – Detailed Notes

Detailed, topic-by-topic notes on Java - from OOPs fundamentals and JVM internals through collections, streams, multithreading, modern language features (Java 14–21) and file I/O.

Each note explains the concept, shows code examples, compares related ideas in tables, and ends sections with a plain-language **"In simple words"** summary. Many notes include diagrams.

## How to use these notes

- Start at the **[Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00-Index.md)** and read in order, or jump to any topic below.
- Every note has **previous / next links** at the top, so you can read straight through.
- Files are numbered 01 to 40 in reading order. Each note's title still shows its original Java series part number (e.g. *Java #22, #23, #24*).

## Repository layout

```
.
├── README.md
└── Notes/
    ├── 00-Index.md           # full table of contents
    ├── NN-Topic-Name.md      # one file per topic, numbered in reading order
    └── diagrams/             # PNG diagrams referenced by the notes
```

## Topics

### Core Java fundamentals

| # | Topic |
|---|---|
| 01 | [OOPs Concepts in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/01-OOP-Concepts.md) |
| 02 | [How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02-How-a-Java-Program-Works.md) |
| 03 | [Primitive Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/03-Primitive-Data-Types.md) |
| 04 | [Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/04-Reference-Data-Types.md) |
| 05 | [Methods and Constructors](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/05-Methods-and-Constructors.md) |
| 06 | [Memory Management and Garbage Collector](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06-Memory-Management-and-Garbage-Collection.md) |
| 07 | [Classes and Generic Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/07-Classes-and-Generics.md) |
| 08 | [Enum, POJO, Singleton and Immutable Classes](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/08-Enum-POJO-Singleton-and-Immutable-Classes.md) |
| 09 | [Interfaces in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/09-Interfaces.md) |
| 10 | [Functional Interface and Lambda Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/10-Functional-Interfaces-and-Lambdas.md) |
| 11 | [Java Reflection](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/11-Reflection.md) |
| 12 | [Annotations](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/12-Annotations.md) |
| 13 | [Exception Handling](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/13-Exception-Handling.md) |
| 14 | [Operators](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/14-Operators.md) |
| 15 | [Control Flow Statements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/15-Control-Flow-Statements.md) |

### Collections and Streams

| # | Topic |
|---|---|
| 16 | [Collections Framework – Parts 1, 2 and 3](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/16-Collections-Framework.md) |
| 17 | [HashMap, LinkedHashMap, TreeMap and Set](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/17-HashMap-LinkedHashMap-TreeMap-and-Set.md) |
| 18 | [Streams in Java 8](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/18-Streams.md) |

### Multithreading and Concurrency

| # | Topic |
|---|---|
| 19 | [Part 1: Process vs Threads](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/19-Multithreading-1-Process-vs-Threads.md) |
| 20 | [Part 2: Thread Creation](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20-Multithreading-2-Thread-Creation.md) |
| 21 | [Part 3: Thread Joining](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21-Multithreading-3-Thread-Joining.md) |
| 22 | [Part 4: Locks and Condition](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22-Multithreading-4-Locks-and-Conditions.md) |
| 23 | [Part 5: Lock-Free Concurrency (CAS)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/23-Multithreading-5-Lock-Free-Concurrency.md) |
| 24 | [Part 6: Thread Pools and ThreadPoolExecutor](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/24-Multithreading-6-Thread-Pools.md) |
| 25 | [Part 7: Future, Callable and CompletableFuture](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/25-Multithreading-7-Future-and-CompletableFuture.md) |
| 26 | [Part 8: Fork-Join Pool and the Executors Pools](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/26-Multithreading-8-ForkJoin-Pool.md) |
| 27 | [Part 9: Shutdown and Scheduled ThreadPool](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/27-Multithreading-9-Shutdown-and-Scheduled-Pools.md) |
| 28 | [ThreadLocal and Virtual Thread vs Platform Thread](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28-ThreadLocal-and-Virtual-Threads.md) |

### Tooling and Modern Java (8 → 21)

| # | Topic |
|---|---|
| 29 | [Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/29-Project-Lombok.md) |
| 30 | [Java 21: SequencedCollection, SequencedSet and SequencedMap](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/30-Sequenced-Collections.md) |
| 31 | [Java 17: Sealed Classes and Interfaces](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/31-Sealed-Classes.md) |
| 32 | [Java 14: Switch Expression and Enhancements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/32-Switch-Expressions.md) |
| 33 | [Java 16: Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/33-Pattern-Matching-for-instanceof.md) |
| 34 | [Java 21: Pattern Matching for Switch](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/34-Pattern-Matching-for-switch.md) |
| 35 | [Java 16: Records](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/35-Records.md) |
| 36 | [Java 15: Text Blocks](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/36-Text-Blocks.md) |
| 37 | [Optionals (Java 8–11)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/37-Optional.md) |

### File Handling and I/O

| # | Topic |
|---|---|
| 38 | [Traditional File Handling via Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38-File-Handling-with-Streams.md) |
| 39 | [Java NIO (File IO) – Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39-NIO-Part-1-Files-and-Paths.md) |
| 40 | [Java NIO – Parts 2 and 3: Buffer and FileChannel](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40-NIO-Buffer-and-FileChannel.md) |

## Suggested learning path

1. **Foundations** — 01 → 15 (OOPs, JVM, data types, classes, interfaces, exceptions).
2. **Collections & Streams** — 16 → 18.
3. **Concurrency** — 19 → 28, read in order; each part builds on the previous one.
4. **Modern Java & I/O** — 29 → 40, in any order.
