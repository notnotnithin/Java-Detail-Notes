# Java NIO (File IO) – Part 2 and 3: Buffer and FileChannel (Java #50–51)

<!-- nav -->
⬅ [39 Java NIO (File IO) – Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39-NIO-Part-1-Files-and-Paths.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00-Index.md)
<!-- nav -->

Source: https://drive.google.com/file/d/14Yf5NS5tR7dkBGwPOc3rPAAzURWV4i7k/view?usp=drive_link

In [39 NIO Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39-NIO-Part-1-Files-and-Paths.md) we saw the enhancements NIO (File I/O) provides compared to stream based file handling. Here we cover the implementation part.

## 1. The 2 important parts of NIO (File I/O)

1. **Buffer**
2. **Channel**

**In Buffer:**

- Data always flows in a buffer.
- **We** create and manage the buffer (NOT the framework).

**In Channel:**

- Consider it as a replacement of streams (`FileInputStream` and `FileOutputStream`).
- The channel is the one which actually **moves the data**.

**During write:** the application fills the buffer → the channel drains the buffer (reads the data and sends it down to) → OS → disk.

**During read:** the application passes an empty buffer to the channel → it goes to the OS/disk and fetches the data → the channel fills the buffer and hands it back → the application drains the buffer.

**In simple words:** the buffer is a tray, the channel is the waiter. For a write you fill the tray and the waiter carries it to the disk. For a read you hand over an empty tray and the waiter brings it back filled.

## 2. Understand Buffer in NIO (File I/O)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/40-NIO-Buffer-and-FileChannel-01.png)

`Buffer` (abstract) holds `int position; int limit; int capacity;`. `ByteBuffer` (abstract) extends it, and has three kinds:

| Kind | What it does | How to create |
|---|---|---|
| `HeapByteBuffer` | creates the buffer in **heap** memory | `ByteBuffer.allocate(capacity)` (`position = 0`, `limit = capacity`) |
| `DirectByteBuffer` | creates the buffer in **native** memory | `ByteBuffer.allocateDirect(capacity)` (`position = 0`, `limit = capacity`) |
| `MappedByteBuffer` | **no buffer is created** (neither in JVM heap nor native memory). Data is served directly from the **OS page cache** (via the virtual address concept) | `channel.map(...)` |

The write and read method definitions are the same for all the different types of buffer, only the internal implementation changes.

### The fields: capacity, position, limit

- **Capacity:** total size of the buffer. **Never changes** after creation.
- **Position:** where the **next read/write will happen**. Moves forward automatically.
- **Limit:** the **boundary (exclusive)**. We cannot read/write beyond the limit.

```
position <= limit <= capacity
```

### Example

```java
ByteBuffer buff = ByteBuffer.allocate(6);   // creating HeapByteBuffer
// [ _ , _ , _ , _ , _ , _ ]
// position = 0, limit = 6 (boundary which is exclusive), capacity = 6 (total buffer size)

buff.put((byte) 10);     // put(..) method to write in the buffer
buff.put((byte) 20);
buff.put((byte) 30);
// [ 10 , 20 , 30 , _ , _ , _ ]
// position = 3, limit = 6, capacity = 6
```

Now say we have to read the data which is present within the buffer: `buff.get();` (the `get()` method reads from the buffer). This would read position 3 and return garbage. So we have to go back to the beginning, and that is where the **limit** field comes into the picture.

```java
buff.flip();    // switches our buffer from WRITE to READ mode
// limit = 3 (limit = position), position = 0, capacity = 6

buff.get();     // returns 10   (position = 1)
buff.get();     // returns 20   (position = 2)
buff.get();     // returns 30   (position = 3)
buff.get();     // position == limit, so no further READ is allowed
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/40-NIO-Buffer-and-FileChannel-02.png)

- To read the data again from the start (second time) we can call `flip()` again or call **`rewind()`**. They reset pointers: `flip()` changes both (`limit = position`, `position = 0`), whereas `rewind()` touches only one, i.e. `position = 0`.
- After reading, to reuse the buffer again for writing we call **`buff.clear()`**: this switches the buffer back from READ to WRITE mode and resets all pointers: `position = 0`, `limit = 6`, `capacity = 6`.

Now we understand what a buffer is and how to write and read a byte from it (using `put(..)` and `get()`).

## 3. Writing and reading int, double, long ...

**Doubt:** okay, I understand how to write and read a byte. But what if I have to write/read data as `int`, `double`, `long` etc.?

Say we have to store the int 65. An int is 4 bytes. With a plain `ByteBuffer` we would have to manually write each byte of the integer 65:

```java
ByteBuffer bb = ByteBuffer.allocate(4);
bb.put((byte) 0);
bb.put((byte) 0);
bb.put((byte) 0);
bb.put((byte) 65);
```

And while reading we have to read all 4 bytes and club them together to make the int back. That is an overhead (similar to the `DataInputStream` use case in streams, see [38 Traditional File Handling](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/38-File-Handling-with-Streams.md)).

In NIO (File I/O) we can do this in two ways.

### Approach 1: typed views (`IntBuffer`, `LongBuffer` ...)

```java
ByteBuffer bb = ByteBuffer.allocate(100);

IntBuffer ib = bb.asIntBuffer();   // same bytes memory but different interpretation

ib.put(65);

ib.flip();                         // switch from write to read mode

int val = ib.get();

System.out.println(val);           // 65
```

So `ByteBuffer` provides different **typed views over the same bytes** (in simple words: same bytes, different interpretation):

```java
ByteBuffer bb = ByteBuffer.allocate(100);
CharBuffer   cb = bb.asCharBuffer();     // 2 bytes per element
ShortBuffer  sb = bb.asShortBuffer();    // 2 bytes
IntBuffer    ib = bb.asIntBuffer();      // 4 bytes
LongBuffer   lb = bb.asLongBuffer();     // 8 bytes
FloatBuffer  fb = bb.asFloatBuffer();    // 4 bytes
DoubleBuffer db = bb.asDoubleBuffer();   // 8 bytes
```

**One very important point:**

```java
ByteBuffer bb = ByteBuffer.allocate(100);
IntBuffer ib = bb.asIntBuffer();
```

`ByteBuffer` and `IntBuffer` both point to the **same memory of bytes**, but they **maintain their own position, limit and capacity** fields. An int writes and reads bytes in groups of 4, so the capacity of `ib` is 100 / 4 = 25.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/40-NIO-Buffer-and-FileChannel-03.png)

**Channel:**

- Works only with `ByteBuffer` (not `IntBuffer`, `LongBuffer` etc.).
- Also the buffer should be in **READ mode**, as the channel drains the buffer and sends it to the OS.

Write flow: application fills the buffer → the channel drains the buffer → OS/disk.

So when we do this:

```java
ByteBuffer bb = ByteBuffer.allocate(100);
IntBuffer ib = bb.asIntBuffer();
ib.put(65);
```

only `ib` (the IntBuffer) position is changing, not `bb` (the ByteBuffer): `ib.position = 4`... (one int written), but `bb.position = 0`. And before sending it to the channel, we need the buffer to be in READ mode, and the channel only accepts a `ByteBuffer`. If we do `bb.flip();` internally it will do `bb.limit = bb.position` (= 0) and `bb.position = 0`, so the limit becomes 0. **This is wrong.**

So before we send it to the channel, we need to update the position of the `ByteBuffer` too:

```java
ByteBuffer bb = ByteBuffer.allocate(100);
IntBuffer ib = bb.asIntBuffer();
ib.put(65);

bb.position(ib.position() * 4);   // 1 int written = 4 bytes
bb.flip();
```

### Approach 2: `putInt`, `getInt` and friends directly on the ByteBuffer

```java
ByteBuffer bb = ByteBuffer.allocate(100);

bb.putInt(65);

int val = bb.getInt();     // after flip() in a real read
System.out.println(val);   // 65
```

(After `putInt`, call `bb.flip()` before `getInt()` so the position starts at the beginning.)

No different object is created to handle int, long, double etc. `ByteBuffer` itself does the encoding / decoding.

| Put method | Get method |
|---|---|
| `bb.putInt(65);` | `bb.getInt();` |
| `bb.putShort((short) 100);` | `bb.getShort();` |
| `bb.putLong(100L);` | `bb.getLong();` |
| `bb.putChar('A');` | `bb.getChar();` |
| `bb.putFloat(10.5f);` | `bb.getFloat();` |
| `bb.putDouble(10.5);` | `bb.getDouble();` |

So there is no problem like in Approach 1 (the `ByteBuffer` position is updated itself), and we only need:

```java
ByteBuffer bb = ByteBuffer.allocate(100);
bb.putInt(65);
bb.flip();
```

## 4. Random access

**Another doubt:** in the previous topic (NIO advantages over traditional stream file handling) you mentioned that we can read and write at a random position. How to do that?

Random read can be done at **2 levels**: **Buffer level** and **Channel level**.

### Buffer level

Use `put(index, value)` and `get(index)`. They **bypass the position** and give us direct memory control.

```java
ByteBuffer bb = ByteBuffer.allocate(16);

bb.putInt(0, 100);   // write at index 0
bb.putInt(4, 200);   // write at index 4
bb.putInt(8, 300);   // write at index 8

// NOW WE HAVE TO READ SPECIFIC POSITIONS WE WANT
int a = bb.getInt(0);   // 100
int b = bb.getInt(4);   // 200
int c = bb.getInt(8);   // 300

// no flip() required, as position and limit fields are not even maintained (no position movement).
```

A practical (real world) scenario where these random methods are used: when we do `int b = bb.getInt();` it returns the value **and increments the position**. But `int b = bb.getInt(1);` works like a **`peek()`** method: it returns the value but the position is unchanged. So it can be used for peeking, validation etc.

### Channel level

`channel.position(n)` sets where the next read starts (see the `FileChannel` demo below).

## 5. `FileChannel`

In NIO File I/O, `FileChannel` is the class used to read and write files.

In traditional stream based file handling we have many classes: `FileInputStream`, `FileOutputStream`, `BufferedInputStream`, `BufferedOutputStream`, `FileReader`, `FileWriter`, `BufferedReader`, `BufferedWriter`. In NIO File I/O there is only **1: `FileChannel`**.

### Demo of FileChannel: basics

Use cases:

1. use the channel as only **WRITE**
2. use the channel as only **READ**
3. **random read**, both channel level and buffer level
4. use the channel as both READ and WRITE, along with writing and reading **primitive data types**

```java
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.FileChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;

public class FileChannelDemo {

    public static void main(String[] args) throws IOException {

        // Usecase1: use channel as only WRITE
        Path filePath = Path.of("nio_demo_usecase1.txt");
        FileChannel writeChannel = FileChannel.open(filePath,
                StandardOpenOption.WRITE,
                StandardOpenOption.CREATE,
                StandardOpenOption.TRUNCATE_EXISTING);

        String text = "Hello All, how are you!";

        ByteBuffer writeBuf = ByteBuffer.allocate(text.length());

        writeBuf.put(text.getBytes());

        writeBuf.flip();  // before handing over to the channel, change it to READ mode
                          // so that the channel can read it and send it to the OS.

        writeChannel.write(writeBuf);


        // Usecase2: use channel as only READ
        FileChannel readChannel = FileChannel.open(filePath, StandardOpenOption.READ);

        ByteBuffer readBuf = ByteBuffer.allocate(100);   // buffer capacity 100 bytes

        // the file could be more than 100 bytes, but in 1 round it can read up to 100 bytes
        // (buffer size) only. So we need this loop.
        // So we need to pass an EMPTY buffer to the channel, so that it can fill this buffer (WRITE)
        while (readChannel.read(readBuf) != -1) {
            readBuf.flip();            // switch to read-mode, as the application now drains the buffer
            while (readBuf.hasRemaining()) {
                System.out.print((char) readBuf.get());
            }
            readBuf.clear();           // switch back to write-mode
        }


        // Usecase3: Random read: both Channel Level and Buffer Level
        FileChannel randomReadChannel = FileChannel.open(filePath, StandardOpenOption.READ);

        // 1. Channel Level Random Read
        // FileChannel maintains the position (cursor); with every READ this position is updated
        // to indicate where the next read will start.
        randomReadChannel.position(16);   // updated the position, so the next read will start from this byte index.

        ByteBuffer randomReadBuf = ByteBuffer.allocate(11);
        randomReadChannel.read(randomReadBuf);
        randomReadBuf.flip();             // switch to read-mode

        // 2. Buffer Level Random Read, within a buffer doing random read
        System.out.println((char) randomReadBuf.get(0));
        System.out.println((char) randomReadBuf.get(9));


        // Usecase4: Use Channel as both READ and Write, writing Integer, Character
        FileChannel bothReadWriteChannel = FileChannel.open(filePath,
                StandardOpenOption.READ,
                StandardOpenOption.WRITE,
                StandardOpenOption.CREATE,
                StandardOpenOption.TRUNCATE_EXISTING);

        // Write
        ByteBuffer buffWrite = ByteBuffer.allocate(32);
        buffWrite.putInt(100);                 // 4 bytes
        buffWrite.putChar('A');                // 2 bytes
        buffWrite.put("1".getBytes());         // 1 byte

        buffWrite.flip();                      // prepare for read
        bothReadWriteChannel.write(buffWrite);

        // Read first 5 bytes... (here the whole buffer)
        // since we are using the same channel, we need to update its cursor position to start
        bothReadWriteChannel.position(0);
        ByteBuffer buffRead = ByteBuffer.allocate(32);
        bothReadWriteChannel.read(buffRead);   // the channel will fill the buffer with up to 32 bytes
        buffRead.flip();                       // prepare for read
        System.out.println("Int: " + buffRead.getInt());          // 100
        System.out.println("Char: " + buffRead.getChar());        // A
        System.out.println("Byte: " + (char) buffRead.get());     // 1
    }
}
```

(In a real program close each channel, or use try-with-resources. Note that Usecase3 reads from byte index 16 of the text written in Usecase1.)

### Demo of FileChannel: advanced

1. `transferTo`
2. Memory mapping
3. Character encoding use cases

**Usecase 1: `transferTo`**

Without ZERO-COPY:

```java
Path sourcePath = Path.of("transfer_source.txt");
Path destPath = Path.of("transfer_dest.txt");

// we have to read from the source
FileChannel srcChannel = FileChannel.open(sourcePath, StandardOpenOption.READ);

// we have to write to the destination
FileChannel dstChannel = FileChannel.open(destPath,
        StandardOpenOption.WRITE,
        StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING);

ByteBuffer buf = ByteBuffer.allocate(8192);
/* Reading from the source into our JVM buffer (heap memory) */
while (srcChannel.read(buf) != -1) {
    buf.flip();
    while (buf.hasRemaining()) {
        /* Now from our application writing to the destination path */
        dstChannel.write(buf);    // drain fully before the next read
    }
    buf.clear();
}
```

With the ZERO-COPY feature:

```java
Path sourcePath = Path.of("transfer_source.txt");
Path destPath = Path.of("transfer_dest.txt");

// we have to read from the source
FileChannel srcChannel = FileChannel.open(sourcePath, StandardOpenOption.READ);

// we have to write to the destination
FileChannel dstChannel = FileChannel.open(destPath,
        StandardOpenOption.WRITE,
        StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING);

long size = srcChannel.size();   // provides us the file size in bytes
/* Directly moved the file content from OS -> destination, our JVM is bypassed. */
long transferred = srcChannel.transferTo(0, size, dstChannel);   // 0 = file reading position, size = no. of bytes to be transferred
```

**Usecase 2: Memory mapping**

```java
Path mapFile = Path.of("mmap_demo.txt");   // let's say it already has data

FileChannel ch = FileChannel.open(mapFile, StandardOpenOption.READ, StandardOpenOption.WRITE);

// Very important:
// - the OS assigned a virtual address range and created an entry in the VIRTUAL MEMORY AREA.
// - No file data is added in RAM yet.

// Here I have created the virtual address range for the file from byte index 0 to my file size.
// We can decide to map any part of the file, e.g. (100, 200): then only the bytes at
// index 100 to 200 are mapped, and our virtual address range would be 100 bytes only.
MappedByteBuffer mmap = ch.map(FileChannel.MapMode.READ_WRITE, 0, ch.size());

// Now to read the data we do not need the channel: our application (JVM) knows the address
// of the data, it will simply say "read me the data at this address".
// mmap.get(i): this is where the actual read happens, and during the first call a PAGE FAULT
// happens, the OS reads from disk, puts it into RAM and updates the page table.
for (int i = 0; i < mmap.limit(); i++)
    System.out.print((char) mmap.get(i));

// WRITE: modifies the OS page cache directly.
// The OS writes back to disk lazily, as it just marks the page cache page dirty (means this
// page on disk is outdated and needs to be pushed to disk).
// force() makes it immediate.
mmap.put(0, (byte) 'a');
mmap.put(1, (byte) 'b');
mmap.put(2, (byte) 'c');
mmap.force();      // flush page cache to disk now
```

This is the page fault flow from [39 NIO Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39-NIO-Part-1-Files-and-Paths.md).

**Usecase 3: character encoding and decoding**

In NIO File I/O this needs to be handled manually.

```java
Path file = Path.of("chars_demo.txt");

FileChannel ch = FileChannel.open(file, StandardOpenOption.READ,
        StandardOpenOption.WRITE,
        StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING);

// Multi-byte UTF-8: a character like the euro sign takes 3 bytes in UTF-8
/* Encoding part */
ByteBuffer bb = StandardCharsets.UTF_8.encode("Price: 100\u20AC");
ch.write(bb);
```

```java
ch.position(0);
CharsetDecoder decoder = StandardCharsets.UTF_8.newDecoder();

ByteBuffer byteBuf = ByteBuffer.allocate(3);
CharBuffer charBuf = CharBuffer.allocate(6);

while (ch.read(byteBuf) != -1) {
    byteBuf.flip();
    /* Manually decoding part */
    decoder.decode(byteBuf, charBuf, false);
    charBuf.flip();
    System.out.print(charBuf);
    charBuf.clear();

    // this is important: say the decoder needs 2 more bytes to make a char, but that will come
    // in the next read, so it moves the unprocessed byte to the front and sets the position
    // ahead of it, so that the next write does not override the unprocessed byte.
    byteBuf.compact();
}
```

## 6. Runnable demo (Java 11 or later)

```java
import java.io.IOException;
import java.nio.*;
import java.nio.channels.FileChannel;
import java.nio.charset.*;
import java.nio.file.*;

public class NioBuf {
    static void st(String tag, Buffer b) {
        System.out.println(tag + ": position=" + b.position() + " limit=" + b.limit() + " capacity=" + b.capacity());
    }

    public static void main(String[] args) throws IOException {
        ByteBuffer buff = ByteBuffer.allocate(6);
        st("new", buff);
        buff.put((byte) 10); buff.put((byte) 20); buff.put((byte) 30);
        st("after 3 puts", buff);
        buff.flip();
        st("after flip", buff);
        System.out.println(buff.get() + " " + buff.get() + " " + buff.get());
        st("after 3 gets", buff);
        buff.rewind();
        st("after rewind", buff);
        buff.clear();
        st("after clear", buff);

        // views
        ByteBuffer bb = ByteBuffer.allocate(100);
        IntBuffer ib = bb.asIntBuffer();
        ib.put(65);
        st("bb", bb); st("ib", ib);                 // bb untouched, ib position 1, ib capacity 25
        bb.position(ib.position() * 4);
        bb.flip();
        st("bb after fix", bb);

        // approach 2
        ByteBuffer b2 = ByteBuffer.allocate(100);
        b2.putInt(65);
        b2.flip();
        System.out.println(b2.getInt());            // 65

        // absolute access: no position movement
        ByteBuffer r = ByteBuffer.allocate(16);
        r.putInt(0, 100); r.putInt(4, 200); r.putInt(8, 300);
        System.out.println(r.getInt(0) + " " + r.getInt(4) + " " + r.getInt(8));
        st("absolute", r);

        // FileChannel use cases
        Path p = Path.of("nio_demo_usecase1.txt");
        String text = "Hello All, how are you!";
        try (FileChannel w = FileChannel.open(p, StandardOpenOption.WRITE, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING)) {
            ByteBuffer wb = ByteBuffer.allocate(text.length());
            wb.put(text.getBytes());
            wb.flip();
            w.write(wb);
        }
        try (FileChannel rc = FileChannel.open(p, StandardOpenOption.READ)) {
            ByteBuffer rb = ByteBuffer.allocate(10);
            while (rc.read(rb) != -1) {
                rb.flip();
                while (rb.hasRemaining()) System.out.print((char) rb.get());
                rb.clear();
            }
            System.out.println();
            rc.position(6);
            ByteBuffer rr = ByteBuffer.allocate(3);
            rc.read(rr);
            rr.flip();
            System.out.println((char) rr.get(0) + "" + (char) rr.get(2));
        }

        // read + write + primitives
        try (FileChannel both = FileChannel.open(p, StandardOpenOption.READ, StandardOpenOption.WRITE, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING)) {
            ByteBuffer bw = ByteBuffer.allocate(32);
            bw.putInt(100); bw.putChar('A'); bw.put("1".getBytes());
            bw.flip();
            both.write(bw);
            both.position(0);
            ByteBuffer br = ByteBuffer.allocate(32);
            both.read(br);
            br.flip();
            System.out.println("Int: " + br.getInt() + " Char: " + br.getChar() + " Byte: " + (char) br.get());
        }

        // transferTo
        Files.writeString(Path.of("transfer_source.txt"), "zero copy demo");
        try (FileChannel src = FileChannel.open(Path.of("transfer_source.txt"), StandardOpenOption.READ);
             FileChannel dst = FileChannel.open(Path.of("transfer_dest.txt"), StandardOpenOption.WRITE, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING)) {
            long transferred = src.transferTo(0, src.size(), dst);
            System.out.println("transferred " + transferred);
        }

        // memory mapping
        Path mapFile = Path.of("mmap_demo.txt");
        Files.writeString(mapFile, "xxxxxxxxxx");
        try (FileChannel ch = FileChannel.open(mapFile, StandardOpenOption.READ, StandardOpenOption.WRITE)) {
            MappedByteBuffer mmap = ch.map(FileChannel.MapMode.READ_WRITE, 0, ch.size());
            mmap.put(0, (byte) 'a'); mmap.put(1, (byte) 'b'); mmap.put(2, (byte) 'c');
            mmap.force();
            for (int i = 0; i < mmap.limit(); i++) System.out.print((char) mmap.get(i));
            System.out.println();
        }

        // manual char encoding / decoding
        Path cf = Path.of("chars_demo.txt");
        try (FileChannel ch = FileChannel.open(cf, StandardOpenOption.READ, StandardOpenOption.WRITE, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING)) {
            ByteBuffer enc = StandardCharsets.UTF_8.encode("Price: 100€");   // euro sign = 3 bytes in UTF-8
            ch.write(enc);
            ch.position(0);
            CharsetDecoder decoder = StandardCharsets.UTF_8.newDecoder();
            ByteBuffer byteBuf = ByteBuffer.allocate(4);
            CharBuffer charBuf = CharBuffer.allocate(8);
            while (ch.read(byteBuf) != -1) {
                byteBuf.flip();
                decoder.decode(byteBuf, charBuf, false);
                charBuf.flip();
                System.out.print(charBuf);
                charBuf.clear();
                byteBuf.compact();        // keep an incomplete character's bytes for the next read
            }
            System.out.println();
        }
    }
}
```

Output:

```
new: position=0 limit=6 capacity=6
after 3 puts: position=3 limit=6 capacity=6
after flip: position=0 limit=3 capacity=6
10 20 30
after 3 gets: position=3 limit=3 capacity=6
after rewind: position=0 limit=3 capacity=6
after clear: position=0 limit=6 capacity=6
bb: position=0 limit=100 capacity=100
ib: position=1 limit=25 capacity=25
bb after fix: position=0 limit=4 capacity=100
65
100 200 300
absolute: position=0 limit=16 capacity=16
Hello All, how are you!
Al
Int: 100 Char: A Byte: 1
transferred 14
abcxxxxxxx
Price: 100€
```

| Method | What it does |
|---|---|
| `put` / `get` | write / read at the position, position moves |
| `put(index, v)` / `get(index)` | write / read at an index, position unchanged |
| `flip()` | WRITE → READ: `limit = position`, `position = 0` |
| `rewind()` | `position = 0` only (read again) |
| `clear()` | back to WRITE: `position = 0`, `limit = capacity` |
| `compact()` | keep the unread bytes, move them to the front, position after them |
| `hasRemaining()` | `position < limit` |

**In simple words:** a buffer is an array with a cursor (`position`) and a fence (`limit`). Fill it with `put`, `flip` it, drain it with `get`, then `clear` it to fill again. A channel only ever takes a flipped `ByteBuffer` to write and fills an empty one on read. Typed views, absolute `get/put`, `transferTo`, memory mapping and `compact()` for half-read characters are the extras that make NIO more powerful than plain streams.

---

<!-- nav -->
⬅ [39 Java NIO (File IO) – Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39-NIO-Part-1-Files-and-Paths.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00-Index.md)
<!-- nav -->
