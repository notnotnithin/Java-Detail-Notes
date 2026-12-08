# Traditional File Handling via Streams (Java #48)

<!-- nav -->
⬅ [47 Optionals (Java 8–11)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/47_Optionals_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [49 Java NIO (File IO) – Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/49_NIO_Part1_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1wJ38eciZvOcftxCabNVBA-DefsaZbd8h/view?usp=drive_link

## 1. The big picture

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/48_Traditional_File_Handling_Notes-01.png)

### `File` (java.io)

```java
File file = new File("Sample.txt");
```

This does **not** open, read or write the file. It just **represents a filesystem path** and provides helper methods to interact with that path via the OS:

- Path helper methods: `file.getName()`, `file.getAbsolutePath()`
- Metadata helper methods: `file.exists()`, `file.isDirectory()`, `file.lastModified()`
- File operation helper methods: `file.createNewFile()`, `file.delete()`, `file.mkdir()`

### Input/Output Streams

The streams are the ones which actually **make OS system calls** to open, read and write files. Consider a stream as the **bridge to the OS to manage a file.**

Input/Output streams internally make use of the **Decorator design pattern** (see the LLD notes).

## 2. 1st layer: `InputStream` / `OutputStream` (bytes)

- `OutputStream`: abstract class for **writing bytes**.
- `InputStream`: abstract class for **reading bytes**.

At the lowest level, no matter whether we are reading or writing characters, integers, images, objects etc., **everything happens in bytes only.**

- Character → encoded → bytes
- Integer → binary → bytes
- Object → serialized → bytes

### Implementation of these abstract classes

- `FileOutputStream`: writes bytes to a file.
- `FileInputStream`: reads bytes from a file.

```java
import java.io.*;

public class ByteStreams {

    public static void main(String[] args) throws IOException {
        /*
          Internally makes OS sys call: Open(path, O_TRUNC)
          If file exists -> content is deleted
          If not -> new file is created

          If we want append behavior:
              new FileOutputStream("sample.txt", true);
          This will append to the existing file and internally makes OS sys call:
              Open(path, O_APPEND)
        */
        FileOutputStream fos = new FileOutputStream("sample.txt");

        // Writing byte by byte to a file
        fos.write(72);        // 'H' in ASCII
        fos.write(105);       // 'i' in ASCII
        fos.write('\n');      // newline

        // writes an entire byte array at once
        byte[] message = "Hello from Shrayansh".getBytes();
        fos.write(message);

        /*
          Always make sure the stream is closed once work is done because:
          - Internally the stream works with the OS, and the OS does not directly touch the disk,
            it also maintains a buffer (kernel buffer), so that needs to be flushed to disk.
          - It makes the stream unusable, meaning once closed the same stream cannot be used
            for write or read operations again.
        */
        fos.close();

        System.out.println("File written successfully.");

        // Reading byte from a file
        File file = new File("sample.txt");
        FileInputStream fis = new FileInputStream(file);

        if (!file.exists()) {
            // file does not exist
            return;
        }

        // Reading byte by byte
        int byteValue;
        /*
          fis.read():
          returns byte value -> 0-255
          or -1 if there is no byte i.e. (EOF)
        */
        while ((byteValue = fis.read()) != -1) {
            System.out.print((char) byteValue);
        }

        fis.close();
    }
}
```

Output (file write): `sample.txt` contains

```
Hi
Hello from Shrayansh
```

Output (file read):

```
--- Reading byte by byte ---
Hi
Hello from Shrayansh
```

## 3. 2nd layer: the Decorator pattern (`BufferedInputStream` / `BufferedOutputStream`)

- While using `FileOutputStream`, each `write()` is a **system call** and calls the OS.
- Similarly, while using `FileInputStream`, each `read()` is a system call and calls the OS.
- During each **system call**, our Java program **stops** and switches to OS kernel mode. The OS reads/writes from disk, then switches back to our code. This **context switch takes time.**
- Assume a file with 10 lakh (1,000,000) bytes and we are reading byte by byte: that is 10 lakh system calls, which could lead to several seconds of overhead.

### Solution: `BufferedInputStream`

Without buffering:

```
read() -> [syscall] -> OS -> disk -> 1 byte
(for a file with 10 lakh bytes: x 1,000,000 times syscall)
```

With buffering:

```
read() -> buffer empty -> [syscall] -> OS -> disk -> 8192 bytes (default)
read() -> buffer hit   -> 1 byte (no syscall, just memory)
read() -> buffer hit   -> 1 byte
...  (8192 bytes read from the buffer)
read() -> buffer empty -> [syscall] -> OS -> disk -> another 8192 bytes
read() -> buffer hit   -> 1 byte
... (~122 syscalls in total)
```

`BufferedInputStream` / `BufferedOutputStream` are good examples of the **Decorator design pattern**: they **wrap** `FileInputStream` / `FileOutputStream` and add buffering capability.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/48_Traditional_File_Handling_Notes-02.png)

- `FileOutputStream` **is-a** `OutputStream` (writes bytes to a file).
- `FilterOutputStream` is the **decorator base class**: it **is-a** `OutputStream` and also **has-a** `OutputStream` inside.
- `BufferedOutputStream` **is-a** `FilterOutputStream`.
- The same structure holds on the input side: `InputStream` → `FileInputStream`, and `FilterInputStream` → `BufferedInputStream`.

```java
public class Buffering {

    public static void main(String[] args) throws IOException {

        // Without buffering, every write() goes to the OS immediately.
        // With buffering: writes are accumulated in memory and flushed in big chunks.
        BufferedOutputStream bos = new BufferedOutputStream(new FileOutputStream("sample.txt"));

        for (int i = 0; i < 1000; i++) {
            /*
              Internally it is stored as bytes only.

              'L' -> 76,  'i' -> 105, 'n' -> 110, 'e' -> 101,
              ' ' -> 32,  '1' -> 49,  '2' -> 50,  '\n' -> 10
              All are single byte values.
            */
            bos.write(("Line " + i + "\n").getBytes());
            // These go to the internal buffer, NOT to disk yet.
        }

        // this close also flushes the written data from buffer to disk.
        bos.close();

        System.out.println("File written successfully.");

        // we WRAP FileInputStream inside BufferedInputStream.
        // BufferedInputStream does NOT replace FileInputStream.
        // It ADDS buffering ON TOP of it. Same API -> just faster.

        /*
          Default is 8192 bytes.
          But if we want, we can also change it:
          new BufferedInputStream(new FileInputStream("sample.txt"), 16384);
        */
        BufferedInputStream bis = new BufferedInputStream(new FileInputStream("sample.txt"));

        // Reading byte by byte, but from the buffer first, and only when the buffer is empty does the call go to the OS
        int byteValue;
        while ((byteValue = bis.read()) != -1) {
            System.out.print((char) byteValue);
        }

        bis.close();
    }
}
```

### Speed comparison

```java
public static void main(String[] args) throws IOException {

    // creates testfile.txt with 50,000 bytes
    FileOutputStream fos = new FileOutputStream("testfile.txt");
    for (int i = 0; i < 50000; i++) {
        fos.write('A' + (i % 26));
    }
    fos.close();

    // speed without buffering
    long start1 = System.nanoTime();
    FileInputStream fis = new FileInputStream("testfile.txt");
    while (fis.read() != -1) {
        /* just consume */
    }
    fis.close();
    long end1 = System.nanoTime();
    System.out.println("Without buffering: " + (end1 - start1) / 1_000_000 + " ms");

    // speed with buffering
    long start2 = System.nanoTime();
    BufferedInputStream bis = new BufferedInputStream(new FileInputStream("testfile.txt"));
    while (bis.read() != -1) {
        /* just consume */
    }
    bis.close();
    long end2 = System.nanoTime();
    System.out.println("With buffering: " + (end2 - start2) / 1_000_000 + " ms");
}
```

Output (on the machine used for this example):

```
Without buffering: 20 ms
With buffering:     3 ms
```

## 4. We can add many layers now: `DataOutputStream` / `DataInputStream`

`FileOutputStream` / `FileInputStream` deal with **bytes**. Until now we were writing and reading without issues because every character we used could be represented using 1 byte.

**Problem:** what if we want to store `int var = 300`? An int is represented by 4 bytes:

```
300 = 00000000 00000000 00000001 00101100
```

So to write it:

```java
fos.write(0);    // byte 1
fos.write(0);    // byte 2
fos.write(1);    // byte 3
fos.write(44);   // byte 4
```

And to read it back we have to read 4 bytes and then reassemble them, which is a very tedious task. Similarly for `long`, `double`, `boolean` etc.

**Solution: `DataOutputStream` / `DataInputStream`.** For primitive data types they handle write and read for us. They just define how to break a primitive data type into bytes and rebuild it back.

Example: break int 300 into 4 bytes in a fixed order `[00][00][01][2C]` → write to file. Read 4 bytes → combine → 300.

```java
public class DataStreams {

    public static void main(String[] args) throws IOException {

        // Imagine saving a "Player" record: id, health, isAlive, timestamp, rank
        /*
          Decorating the output stream with Data stream alone is optional,
          you can decorate with Data stream alone or with both Data stream and Buffered stream.
        */
        DataOutputStream dos = new DataOutputStream(new BufferedOutputStream(new FileOutputStream("player.txt")));

        dos.writeInt(9500);              // player id, exactly 4 bytes
        dos.writeDouble(87.5);           // health, exactly 8 bytes
        dos.writeBoolean(true);          // isAlive, exactly 1 byte
        dos.writeLong(1711234567890L);   // timestamp, exactly 8 bytes
        dos.writeChar('A');              // rank, exactly 2 bytes (UTF-16)
        dos.close();
        System.out.println("Player data written.");

        // MUST read in the EXACT SAME ORDER as written.
        // If we read an int where a double was written, we get a garbage value.
        DataInputStream dis = new DataInputStream(new BufferedInputStream(new FileInputStream("player.txt")));
        int id = dis.readInt();               // reads 4 bytes -> int
        double health = dis.readDouble();     // reads 8 bytes -> double
        boolean isAlive = dis.readBoolean();  // reads 1 byte -> boolean
        long timestamp = dis.readLong();      // reads 8 bytes -> long
        char rank = dis.readChar();           // reads 2 bytes -> char
        dis.close();

        System.out.println(" Player Record ");
        System.out.println("PlayerId: " + id);
        System.out.println("Health: " + health);
        System.out.println("Alive:  " + isAlive);
        System.out.println("Timestamp:  " + timestamp);
        System.out.println("Rank: " + rank);
    }
}
```

## 5. Whole objects: serialization with `ObjectOutputStream` / `ObjectInputStream`

**Problem:** `DataOutputStream` lets us write primitives field by field. But what if we have a whole object with 10 fields? We would have to write each field manually and read them back in order.

**Solution:** serialization along with `ObjectOutputStream` / `ObjectInputStream`.

Java can automatically convert an entire object (and all objects it references) into a stream of bytes, and reconstruct it later. This is called **serialization** (object → bytes) and **deserialization** (bytes → object).

**How to make a class serializable:** just implement the `Serializable` interface.

```java
class Player implements Serializable {

    String name;
    int score;
    double health;
    // transient: will NOT be saved to file
    transient String sessionToken;
    // static fields are NOT serialized either (they belong to the class, not the instance)
    static int totalPlayers = 0;

    Player(String name, int score, double health, String sessionToken) {
        this.name = name;
        this.score = score;
        this.health = health;
        this.sessionToken = sessionToken;
        totalPlayers++;
    }
}
```

```java
public class Serialization {

    public static void main(String[] args) throws IOException, ClassNotFoundException {

        Player player1 = new Player("Shrayansh", 9500, 87.5, "tok_abc123");

        ObjectOutputStream oos = new ObjectOutputStream(
                new BufferedOutputStream(new FileOutputStream("player.txt")));

        oos.writeObject(player1);     // entire object -> bytes -> file
        oos.close();

        // Deserialize it back
        try (ObjectInputStream ois = new ObjectInputStream(
                new BufferedInputStream(new FileInputStream("player.txt")))) {

            // readObject() returns Object, must cast to the right type
            Player loaded = (Player) ois.readObject();
        }
    }
}
```

## 6. Last but important: how to handle characters?

You might say we already did that with `FileOutputStream` and `FileInputStream`:

```java
// Reading byte from a file
File file = new File("sample.txt");
FileInputStream fis = new FileInputStream(file);

if (!file.exists()) {
    // file does not exist
    return;
}

// Reading byte by byte
int byteValue;
/*
  This code is properly showing the file content because:

  - Whatever we wrote in the file is plain English (and each character can be represented by 1 byte)

  - And when we read it, we read byte by byte, so each byte is properly converted to char.
*/
while ((byteValue = fis.read()) != -1) {
    System.out.print((char) byteValue);
}

fis.close();
```

But the problem is: **TEXT has ENCODING.**

Example: the same character can take a different number of bytes in different encodings:

- A character like Devanagari `न` or `₹`: **3 bytes in UTF-8**, **2 bytes in UTF-16**.
- A plain ASCII character like `$`: 1 byte in UTF-8, 2 bytes in UTF-16.

So if we try to read a UTF-8 file using `FileInputStream`, it will read only 1 byte at a time and try to convert it to a char. **We will get garbage for any non-ASCII character.**

### Solution: `OutputStreamWriter` / `InputStreamReader`

- `OutputStreamWriter`: converts chars → encoding specific format → bytes.
- `InputStreamReader`: bytes → decoding specific format → chars.

They wrap the byte streams (**has-a**): `OutputStreamWriter` is a `Writer` and has a `FileOutputStream`; `InputStreamReader` is a `Reader` and has a `FileInputStream`.

```java
public class CharacterStreams {
    public static void main(String[] args) throws IOException {

        // Writing text with OutputStreamWriter
        // We explicitly specify UTF-8 so the file is always written correctly
        OutputStreamWriter writer = new OutputStreamWriter(
                new FileOutputStream("text.txt"),
                StandardCharsets.UTF_8       // always specify this
        );

        writer.write("$");          // single byte in UTF-8 (ASCII)
        writer.write("नमस्ते");       // 3 bytes per char in UTF-8
        writer.close();

        // Reading text with InputStreamReader
        InputStreamReader reader = new InputStreamReader(
                new FileInputStream("text.txt"),
                StandardCharsets.UTF_8
        );

        // read() returns ONE character as int, or -1 at end.
        int ch;
        /*
          - Reader returns 1 decoded character.

          This decoded character is made up from multiple bytes.
        */
        while ((ch = reader.read()) != -1) {
            System.out.print((char) ch);
        }
        reader.close();
    }
}
```

### `BufferedReader` and `BufferedWriter`

This is very similar to `BufferedOutputStream` and `BufferedInputStream`. We can have the layers:

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/48_Traditional_File_Handling_Notes-03.png)

With `BufferedInputStream` underneath, 8192 bytes in 1 syscall are fetched and buffered. Now an `InputStreamReader.read()` call fetches multiple bytes, does the decoding and returns the character.

But this can be made more efficient using **`BufferedReader` and `BufferedWriter`**:

- `BufferedReader` stores many decoded chars (decoding is done by the internal `InputStreamReader`) in a buffer, in a `char[]`.
- It also provides the **`readLine()`** method.

```java
public class BufferedReaderWriter {

    public static void main(String[] args) throws IOException {
        BufferedWriter bw = new BufferedWriter(
                new OutputStreamWriter(
                        new BufferedOutputStream(
                                new FileOutputStream("lines.txt")),
                        StandardCharsets.UTF_8));
        bw.write("hello everyone");
        bw.write("this is Shrayansh");
        bw.close();

        BufferedReader br = new BufferedReader(
                new InputStreamReader(
                        new BufferedInputStream(
                                new FileInputStream("lines.txt")),
                        StandardCharsets.UTF_8));

        String line;
        while ((line = br.readLine()) != null) {
            // Returns null (NOT -1) when end of stream is reached.
            System.out.println(line);
        }
        br.close();
    }
}
```

(`bw.write` does not add a line break by itself: call `bw.newLine()` between the two writes to get two lines in the file.)

## 7. Summary table

| Need | Class | Wraps |
|---|---|---|
| bytes to / from a file | `FileOutputStream` / `FileInputStream` | the OS file |
| fewer system calls | `BufferedOutputStream` / `BufferedInputStream` | a byte stream |
| primitives (int, double, boolean ...) | `DataOutputStream` / `DataInputStream` | a byte stream |
| whole objects | `ObjectOutputStream` / `ObjectInputStream` (class must be `Serializable`) | a byte stream |
| text with an encoding | `OutputStreamWriter` / `InputStreamReader` | a byte stream |
| text, fewer syscalls, `readLine()` | `BufferedWriter` / `BufferedReader` | a Writer / Reader |

## 8. Runnable demo

```java
import java.io.*;
import java.nio.charset.StandardCharsets;

public class IoDemo {

    static class Player implements Serializable {
        String name; int score; double health;
        transient String sessionToken;
        static int totalPlayers = 0;
        Player(String name, int score, double health, String sessionToken) {
            this.name = name; this.score = score; this.health = health; this.sessionToken = sessionToken;
            totalPlayers++;
        }
    }

    public static void main(String[] args) throws IOException, ClassNotFoundException {
        // File: only a path
        File f = new File("sample.txt");
        System.out.println(f.getName() + " exists? " + f.exists());

        // byte streams
        FileOutputStream fos = new FileOutputStream("sample.txt");
        fos.write(72); fos.write(105); fos.write('\n');
        fos.write("Hello from Shrayansh".getBytes());
        fos.close();
        FileInputStream fis = new FileInputStream(f);
        int b;
        while ((b = fis.read()) != -1) System.out.print((char) b);
        fis.close();
        System.out.println();

        // buffering speed
        FileOutputStream big = new FileOutputStream("testfile.txt");
        for (int i = 0; i < 50000; i++) big.write('A' + (i % 26));
        big.close();
        long s1 = System.nanoTime();
        FileInputStream in1 = new FileInputStream("testfile.txt");
        while (in1.read() != -1) { }
        in1.close();
        long e1 = System.nanoTime();
        long s2 = System.nanoTime();
        BufferedInputStream in2 = new BufferedInputStream(new FileInputStream("testfile.txt"));
        while (in2.read() != -1) { }
        in2.close();
        long e2 = System.nanoTime();
        System.out.println("buffered faster? " + ((e2 - s2) < (e1 - s1)));

        // data streams
        DataOutputStream dos = new DataOutputStream(new BufferedOutputStream(new FileOutputStream("player.dat")));
        dos.writeInt(9500); dos.writeDouble(87.5); dos.writeBoolean(true); dos.writeLong(1711234567890L); dos.writeChar('A');
        dos.close();
        DataInputStream dis = new DataInputStream(new BufferedInputStream(new FileInputStream("player.dat")));
        System.out.println(dis.readInt() + " " + dis.readDouble() + " " + dis.readBoolean() + " " + dis.readLong() + " " + dis.readChar());
        dis.close();

        // object streams
        Player p = new Player("Shrayansh", 9500, 87.5, "tok_abc123");
        ObjectOutputStream oos = new ObjectOutputStream(new BufferedOutputStream(new FileOutputStream("player.ser")));
        oos.writeObject(p); oos.close();
        try (ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("player.ser")))) {
            Player loaded = (Player) ois.readObject();
            System.out.println(loaded.name + " " + loaded.score + " token=" + loaded.sessionToken);   // token=null
        }

        // character streams
        OutputStreamWriter w = new OutputStreamWriter(new FileOutputStream("text.txt"), StandardCharsets.UTF_8);
        w.write("$"); w.write("नमस्ते"); w.close();
        InputStreamReader r = new InputStreamReader(new FileInputStream("text.txt"), StandardCharsets.UTF_8);
        int ch;
        while ((ch = r.read()) != -1) System.out.print((char) ch);
        r.close();
        System.out.println();
        System.out.println("bytes in file: " + new File("text.txt").length());   // 1 + 6*3 = 19

        // BufferedReader/Writer
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(new BufferedOutputStream(new FileOutputStream("lines.txt")), StandardCharsets.UTF_8));
        bw.write("hello everyone"); bw.newLine(); bw.write("this is Shrayansh"); bw.close();
        BufferedReader br = new BufferedReader(new InputStreamReader(new BufferedInputStream(new FileInputStream("lines.txt")), StandardCharsets.UTF_8));
        String line;
        while ((line = br.readLine()) != null) System.out.println(line);
        br.close();
    }
}
```

Output:

```
sample.txt exists? false
Hi
Hello from Shrayansh
buffered faster? true
9500 87.5 true 1711234567890 A
Shrayansh 9500 token=null
$नमस्ते
bytes in file: 19
hello everyone
this is Shrayansh
```

**In simple words:** `File` is only a name tag for a path. The streams do the real work, and each stream is like a layer you wrap around another: bytes at the bottom, then buffering to make it fast, then data/object/character layers on top so you can work with ints, objects and text instead of raw bytes. Always close the outermost stream, which flushes and closes everything inside it.

---

<!-- nav -->
⬅ [47 Optionals (Java 8–11)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/47_Optionals_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [49 Java NIO (File IO) – Part 1](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/49_NIO_Part1_Notes.md) ➡
<!-- nav -->
