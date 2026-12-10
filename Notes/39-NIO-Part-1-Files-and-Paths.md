# Java NIO (File IO) – Part 1 (Java #49)

<!-- nav -->
⬅ [38 Traditional File Handling via Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38-File-Handling-with-Streams.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00-Index.md) · [40 Java NIO (File IO) – Part 2 and 3: Buffer and FileChannel](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40-NIO-Buffer-and-FileChannel.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1kmCPgztBpKGmA1aw0VZXlg7T3_M_GBk7/view?usp=drive_link

## 1. NIO (New Input/Output)

NIO is divided in 2 parts:

1. **File IO**
2. **Network IO**

Here we focus on the **File IO** part.

**Question:** when we already have file handling via streams ([38 Traditional File Handling](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38-File-Handling-with-Streams.md)), why do we need NIO (File IO)?

## 2. Advantages of NIO over traditional stream file handling

### 1. Bi-directional

Traditional file handling (streams) is **uni-directional**:

- `FileInputStream`: used for reading from the file.
- `FileOutputStream`: used for writing to the file.

NIO channels are **bi-directional**:

- `FileChannel`: used for both reading and writing.

### 2. Random access

Traditional file handling (streams): data is read **sequentially**. `fis.read()` moves forward only.

NIO (Channel): with a channel we can **jump to any specific position** and start reading from there.

```java
ByteBuffer buf = ByteBuffer.allocate(4);
channel.read(buf, 10);          // read 4 bytes starting at position 10
channel.write(otherBuf, 0);     // write at position 0
```

### 3. Double copying problem

There are two kinds of memory for the JVM:

- **Heap:** managed by the GC.
- **Native memory:** an off-heap region, allocated using C style `malloc()`. The GC does not know about it.

**Traditional file handling (stream):**

```java
BufferedInputStream bis = new BufferedInputStream(new FileInputStream("sample.txt"));
while ((byteValue = bis.read()) != -1) {
    // doing something
}
```

- Internally `BufferedInputStream` creates and manages the buffer.
- And that buffer is stored in **heap** memory.

But internally this happens:

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/39-NIO-Part-1-Files-and-Paths-01.png)

1. JVM allocates a temporary space in native memory (say at address `0xC0001000`).
2. JVM asks the OS to write the file data at address `0xC0001000`. The OS writes it there.
3. JVM copies from native memory to the heap.
4. JVM discards the temporary native memory.

So the file data is **copied 2 times**: (1) from OS to native memory, (2) from native memory to heap memory.

**But why can't the OS write the file data directly to the heap address?**

Say the OS is writing the bytes at the buffer's heap address and the GC runs at that time. The Garbage Collector can **move objects in the heap**, so their address can change, so the OS cannot safely write into heap memory.

```
Heap buffer address = 0x7F3A2B00
OS starts copying the disk data to memory address 0x7F3A2B00
GC runs and moves the heap buffer to 0x8F3B9C00
OS finishes writing to the old address 0x7F3A2B00
But our buffer address is now 0x8F3B9C00 and it got nothing.
```

That is why the OS needs a **fixed memory address which does not change**, and that is where native memory comes into the picture.

Many engineers think: when we create an object like `User userObj = new User();` it is also stored in the heap and also moved during GC, so why does it not impact here? Because in Java we work with **references**, `userObj` holds a reference, not the exact heap address. When the GC moves an object, it also **updates the references** to point to the new location. The OS knows nothing about our references.

**NIO (File IO):**

- The buffer is **created and managed by us** (not by the framework internally).
- And we can create the buffer:
  - **In heap memory** (`ByteBuffer.allocate(n)`): same behaviour as above (2 copies, OS → native and then native → heap).
  - **In native memory** (`ByteBuffer.allocateDirect(n)`): only **1 copy** happens (OS → native memory). Our code reads from native memory itself.

### Who cleans up the native memory?

```java
ByteBuffer directBuf = ByteBuffer.allocateDirect(1024);
```

`allocateDirect` internally calls `malloc(1024)` in native memory and gets an address, say `0xC0001000`.

- The buffer memory is allocated in **native memory**, but the `directBuf` **object** (with capacity: 1024, address: 0xC0001000, a cleaner object) is stored in the **heap**, with the reference `directBuf` on the stack.
- That small heap object is subject to GC. When the GC runs on this `directBuf` object, it also triggers the **Cleaner**, which holds a **Deallocator** runnable that goes and frees the memory at address `0xC0001000`.

**But this has a RISK:**

```java
ByteBuffer directBuf1   = ByteBuffer.allocateDirect(10MB);
// ...
ByteBuffer directBuf100 = ByteBuffer.allocateDirect(10MB);
```

- `directBuf1` ... `directBuf100` consume very little heap space (each is an object with a few fields only), but native memory used is **1 GB in total**.
- Say those buffer objects are eligible for GC. But the GC decides when to collect. Even though there is no reference to these objects, the GC is not bound to run immediately. The GC can only see heap memory, and it sees that the heap is doing okay, so no need to run now.
- But native memory already has 1 GB consumed, and it keeps on growing while the GC never runs. Soon we will **run out of native memory**.

So the recommendation: when we create objects in native memory, we should **explicitly call the cleaner** (for example `directBuf.cleaner().clean();` which calls `free()` immediately). In recent Java versions this internal `cleaner()` method is not accessible from normal code, so the practical ways are to reuse direct buffers instead of allocating many, to limit them with `-XX:MaxDirectMemorySize`, or to use the newer memory APIs that give explicit control.

### 4. Zero-copy

Use case: we have to read the file data from disk and send it to a destination.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/39-NIO-Part-1-Files-and-Paths-02.png)

**Traditional file handling (stream):**

1. Our application (JVM) calls `read(filepath)`.
2. The OS calls `read()` on the disk.
3. Data is copied to the kernel buffer.
4. Data is copied to the JVM buffer (heap or native memory).
5. JVM calls `write()` to the socket buffer, and the data goes to the destination.

**NIO (File IO):** provides the option of **"zero copy"**: directly from the OS it goes to the destination, and our **JVM is skipped**.

1. Application calls `transferTo(destination, ...)`.
2. The OS reads from the disk.
3. Data is copied to the kernel buffer.
4. It is sent to the socket buffer, and on to the destination.

(Zero copy does not mean zero copying of data, but it means that our JVM is bypassed.)

```java
FileChannel source = FileChannel.open(Paths.get("big.log"), StandardOpenOption.READ);
source.transferTo(0, source.size(), destinationChannel);     // JVM never holds the bytes
```

**Note:** this is what **Kafka** uses while transferring data from its log file to the consumer, and it is one of the reasons which makes Kafka fast.

### 5. Memory mapping

**Traditional file handling (stream):** we need to read the bytes from the file:

1. JVM calls `read()`.
2. The OS checks: is the file present in the **page cache**?
3. No: read from the disk. (Yes: go to step 5.)
4. The data is added to the page cache.
5. The data is returned to the JVM.
6. The file bytes are stored in the JVM buffer (either heap or native memory).

**Problem:** the same byte of the file is stored at **2 places**:

1. the **page cache of the OS**
2. the **JVM buffer** (heap or native memory)

**NIO memory mapping feature:** the aim is to **remove this duplicate**. With the memory mapping feature of NIO, the JVM does not need to maintain the data itself: the OS page cache entry is used directly.

This helps in:

- Saving space (RAM).
- Saving CPU cycles (which are required to copy the data).

**But how is it done?**

**RAM** is considered as an array of bytes, with physical addresses (`0x0000`, `0x0001`, ... `0xA700` ... `0xF600` ...). No process directly works with physical addresses. Why? Because process 1 might write at `0x0001` and process 2 might also write at `0x0001`: **CLASH**, they will overwrite each other.

To protect one process from another, the concept of **virtual address** exists. Each process gets a chunk of RAM, and the virtual address mapping is done and stored in a **page table** (for each process the OS maintains a page table).

**Example:** a process can request memory allocation for different purposes and at different times. Say it asks for 1 GB of memory for storing file data in memory (the NIO memory map scenario: `FileChannel.map()`).

1. The process asks the OS.
2. The OS just assigns a **virtual address range** and stores it in its **VMA (Virtual Memory Area)**: `Virtual_start = 0x7000`, `Virtual_end = 0x40007000` (1 GB = 1,073,741,824 bytes), owner = Process 1, backed by = `file.txt`. **It does NOT reserve any RAM at this point.**
3. The OS returns the memory address range `0x7000 - 0x40007000` to the process.

At this point the page table is **empty**, no memory is reserved in RAM. Only the virtual address range is stored in the VMA and given to the process. Each process gets a range of virtual addresses, and the process does not know whether it is a virtual address or a physical address.

### Now the process reads file data

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/39-NIO-Part-1-Files-and-Paths-03.png)

Say the JVM wants to **read byte 256** of the file. It simply does: base virtual address + 256 = `0x7000` (28672 in decimal) + 256 = 28928 decimal = `0x7100`. So: read the byte at address `0x7100`.

1. The CPU asks the **MMU (Memory Management Unit)**: "virtual address `0x7100`, can you give me the physical address?"
2. The OS works with pages of **4 KB**, not with individual bytes, so the MMU needs to know which page holds this byte: page no = 28928 / 4096 = 7.
3. MMU looks in the process page table: is the mapping found? If **YES**: return the base physical address, compute the exact address = base physical address + offset (offset = virtual address % 4096, `0x7100` % 4096 = 256 byte, so the real physical address = base physical address + 256, for example `0xB100`), and read from that real physical address.
4. If **NO**, a **page fault** happens and the OS takes over:
   - The OS checks the **VMA**: is `0x7100` in the Process 1 range? Yes.
   - The OS now has to read the data from the file. It knows the file path, but it needs to know which byte we are interested in. It does a simple calculation: `0x7100` (28928) - `0x7000` (28672, virtual base address) = **256 byte** from the file.
   - But the OS always works with **4 KB pages**, so it needs to know which 4 KB page to read: bytes 0-4095 = page 0, 4096-8191 = page 1, ... Page = 256 / 4096 = **0**.
   - So the OS reads page 0 of `file.txt`: the file system checks where page 0 of `file.txt` is stored and returns it.
   - The OS finds space in RAM and stores the page, say at base address `0xB000`.
   - The OS **stores the mapping** (page 0 → `0xB000`) in the process page table and the read is retried.

So with this flow, **the JVM does not need to store the file data in its heap or native memory. All it stores is the virtual address, and the rest is done.** Also, the OS is only involved when the MMU does not find an entry (**page fault**) in the process page table, so context switching reduces a lot.

## 3. Runnable demo

```java
import java.io.*;
import java.nio.ByteBuffer;
import java.nio.MappedByteBuffer;
import java.nio.channels.FileChannel;
import java.nio.file.*;

public class NioDemo {
    public static void main(String[] args) throws IOException {
        Path file = Paths.get("nio_demo.txt");
        Files.writeString(file, "0123456789ABCDEF");

        // one channel for both reading and writing, with random access
        try (FileChannel ch = FileChannel.open(file, StandardOpenOption.READ, StandardOpenOption.WRITE)) {
            ByteBuffer buf = ByteBuffer.allocate(4);              // heap buffer (2 copies internally)
            ch.read(buf, 10);                                     // jump to position 10 and read
            buf.flip();
            System.out.println(new String(buf.array(), 0, buf.limit()));   // ABCD

            ByteBuffer direct = ByteBuffer.allocateDirect(1024);  // native memory buffer (1 copy)
            System.out.println("direct? " + direct.isDirect());   // true
            ch.write(ByteBuffer.wrap("xyz".getBytes()), 0);       // write at position 0
            System.out.println("size = " + ch.size());

            // zero copy: file to another channel without going through our buffers
            try (FileChannel out = FileChannel.open(Paths.get("nio_copy.txt"),
                    StandardOpenOption.CREATE, StandardOpenOption.WRITE, StandardOpenOption.TRUNCATE_EXISTING)) {
                long n = ch.transferTo(0, ch.size(), out);
                System.out.println("transferred " + n + " bytes");
            }

            // memory mapping: the file looks like an array of bytes in memory
            MappedByteBuffer map = ch.map(FileChannel.MapMode.READ_WRITE, 0, ch.size());
            System.out.println((char) map.get(3));                // 3
            map.put(3, (byte) 'Z');
            map.force();
        }
        System.out.println(Files.readString(file));               // xyzZ456789ABCDEF
    }
}
```

Output:

```
ABCD
direct? true
size = 16
transferred 16 bytes
3
xyzZ456789ABCDEF
```

| | Traditional streams | NIO (File IO) |
|---|---|---|
| Direction | one way (input or output) | bi-directional (`FileChannel`) |
| Position | sequential only | jump to any position |
| Buffer | internal, in heap (2 copies) | ours; heap (2 copies) or direct/native (1 copy) |
| File to destination | through the JVM | `transferTo` (zero copy, JVM bypassed) |
| Large files | read into JVM buffers | memory mapping, OS page cache used directly |

**In simple words:** streams are a one-way conveyor belt that always walks through JVM-owned buffers. A `FileChannel` is a two-way door where you pick the position, pick the buffer (even one outside the garbage collector's reach), let the OS ship data straight to the destination (`transferTo`), or map the file into memory so the OS page cache is the only copy.

---

<!-- nav -->
⬅ [38 Traditional File Handling via Streams](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38-File-Handling-with-Streams.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00-Index.md) · [40 Java NIO (File IO) – Part 2 and 3: Buffer and FileChannel](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/40-NIO-Buffer-and-FileChannel.md) ➡
<!-- nav -->
