# Java Variables – Primitive Data Types in Depth (Java #4, #5)

<!-- nav -->
⬅ [02–03 How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02_03_How_Java_Program_Works_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [06 Java Variables – Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1vWVJ9nAIbih0vier0XD-jFaUCujWuYnU/view?usp=drive_link

## 1. What is a variable?

- It is a **container which holds a value**.
- How to declare: `DataType variableName = value;`

```java
int x = 1;
boolean xyz = true;
//  ^         ^      ^
// datatype  name   value
```

- Java is a **statically typed** language, i.e. we mandatorily have to define the datatype of a variable.
- Java is a **strongly typed** language, i.e. there is a restriction on what value can be assigned to a variable.

```java
int age = 25;
// age = "twenty five";   // compile error: String cannot be converted to int
```

**In simple words:** a variable is a labelled box. In Java you must say what kind of thing goes in the box when you create it, and Java will refuse to put the wrong kind in.

### Variable naming convention

- The variable name is **case sensitive**.
- The name can be any legal identifier, i.e. it can contain Unicode letters and digits.
- The name can start with `$`, `_` (underscore) or a letter.
- The name cannot be a Java reserved keyword like `new`, `class`, `while`, `for`, `interface`, `int`, `float` etc.
- The name should be in small letters if it contains only one word, else **camelCase** should be followed.
- For a constant, the name should be defined in **CAPITAL LETTERS**.

```java
int studentAge = 20;                 // camelCase
int age = 20;                        // single word, small letters
final double PI = 3.14159;           // constant, capital letters
int _count = 0;                      // can start with _
int $price = 100;                    // can start with $
// int 1stValue = 1;                 // error: cannot start with a digit
// int class = 5;                    // error: reserved keyword
```

## 2. Types of variables

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/04_05_Primitive_Data_Types_Notes-01.png)

There are **8 types of primitive variables**.

| # | Type | Size | Range | Default |
|---|---|---|---|---|
| 1 | `char` | 2 bytes (16 bits) | 0 to 65535, i.e. `'\u0000'` to `'￿'` | `'\u0000'` (NUL) |
| 2 | `byte` | 1 byte (8 bits), signed 2's complement | -128 to 127 | 0 |
| 3 | `short` | 2 bytes (16 bits), signed 2's complement | -32768 to 32767 | 0 |
| 4 | `int` | 4 bytes (32 bits), signed 2's complement | -2^31 to 2^31 - 1 | 0 |
| 5 | `long` | 8 bytes (64 bits), signed 2's complement | -2^63 to 2^63 - 1 | 0 |
| 6 | `float` | 4 bytes (32 bits) | fractional, see section 5 | 0.0f |
| 7 | `double` | 8 bytes (64 bits) | fractional, see section 5 | 0.0d |
| 8 | `boolean` | 1 bit | `true` or `false` | `false` |

- `char` is the character representation of ASCII (Unicode) values.
- **Integral types:** char, byte, short, int, long. **Fractional types:** float, double.
- For a `long` literal we write an `L` after the number: `long var = 100L;` The `L` signifies that it is a long type.

```java
public class PrimitiveDemo {
    public static void main(String[] args) {
        char c = 'A';
        byte b = 127;
        short s = 32767;
        int i = 2147483647;
        long l = 100L;
        float f = 4.125f;
        double d = 20d;
        boolean flag = true;

        System.out.println(c + " " + b + " " + s + " " + i + " " + l + " " + f + " " + d + " " + flag);
        System.out.println(Byte.MIN_VALUE + " to " + Byte.MAX_VALUE);
        System.out.println(Integer.MIN_VALUE + " to " + Integer.MAX_VALUE);
        System.out.println(Long.MIN_VALUE + " to " + Long.MAX_VALUE);
        System.out.println((int) Character.MAX_VALUE);     // 65535
    }
}
```

**In simple words:** pick the smallest type that safely holds your value. `int` is the usual choice for whole numbers, `long` when the number can be very big, `double` for decimals and `boolean` for yes/no.

### 2.1 Why byte goes from -128 to 127 (signed 2's complement)

For `byte`, 1 bit is the **sign** and the other 7 bits hold the number.
- First bit `0` means **positive**.
- First bit `1` means **negative**.

**2's complement = complement + 1.** Take 3 (shown in 4 bits to keep it short):

| Step | Bits |
|---|---|
| +3 | `0011` |
| complement (flip every bit) | `1100` |
| add 1 → 2's complement, which is -3 | `1101` |

Check by adding +3 and -3:

```
  0011   (+3)
+ 1101   (-3)
------
 10000   -> the carry out of the 4th bit is dropped -> 0000, i.e. 0
```

So in total 7 bits represent the number and the last (leftmost) bit represents the sign.

```java
byte b = 3;
System.out.println(Integer.toBinaryString(b & 0xFF));      // 11
System.out.println(Integer.toBinaryString((byte) -3 & 0xFF)); // 11111101  (8-bit 2's complement of 3)
System.out.println(3 + (-3));                              // 0
```

## 3. Types of conversion

### 3.1 Widening / automatic conversion
Automatic conversion when we go from a **lower datatype to a higher datatype**.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/04_05_Primitive_Data_Types_Notes-02.png)

```java
int var = 10;
long varLong = var;     // automatically converted int to long
```

### 3.2 Narrowing / down-casting / explicit conversion
- The opposite of widening, i.e. going from a **higher datatype to a lower datatype**.
- Down-casting does **not** happen automatically, so we have to do it manually.

```java
int integerVariable = 10;
byte byteVariable = (byte) integerVariable;
```

- If we down-cast beyond the range, it **wraps around** again from -128 and goes on.
  - If `integerVariable` is 128, then `byteVariable` becomes **-128** (the next after 127 is -128 for byte).
  - If it is 148, then `byteVariable` becomes **-108**.

```java
int a = 128;
System.out.println((byte) a);   // -128
int b = 148;
System.out.println((byte) b);   // -108
```

### 3.3 Promotion during an expression
- This happens internally during an expression.
- As soon as the value of the expression crosses the range of the datatype, promotion happens internally to a higher datatype.
- `byte` and `short` are promoted to `int`.

```java
byte a = 1;
byte b = 127;
// byte sum = a + b;        // won't compile: a + b is promoted to int
int sum = a + b;            // declare it as int, as the result is int
byte forced = (byte) (a + b);   // explicit down-cast is possible, but the value changes: -128
```

So we have to declare it as `int` as the result will be `int`. Although we can explicitly down-cast it, the value will change as per the down-casting rules. This is known as **explicit casting during an expression**.

- In an expression, if one operand is of a higher datatype, all the others are automatically converted to the higher datatype.

```java
int a = 34;
double doubleVar = 20d;
// int sum = a + doubleVar;       // error: result is double
double sum = a + doubleVar;       // 54.0
```

**In simple words:** small to big is safe, Java does it for you. Big to small can lose data, so Java wants you to say it with a cast and the value may wrap around. Inside an expression, everything smaller than `int` is first lifted to `int`, and a mix of types is lifted to the biggest one.

## 4. Kinds of variables

| Kind | Meaning |
|---|---|
| **Member / instance variable** | A variable of the class. It is created when an object of the class containing it is created, so each object has its **own individual copy**. |
| **Local variable** | Defined **inside a method**. When the method finishes, it is destroyed. |
| **Static / class variable** | Only **one copy** exists, shared by all objects. It is accessed using the class name. |
| **Method parameters** | Variables that are passed to a method. |
| **Constructor parameters** | Variables that are passed to a constructor. |

```java
class Counter {
    int instanceCount = 0;            // member / instance variable: one per object
    static int totalObjects = 0;      // static / class variable: one for the whole class

    Counter(int start) {              // constructor parameter
        this.instanceCount = start;
        totalObjects++;
    }

    int add(int by) {                 // method parameter
        int result = instanceCount + by;   // local variable: destroyed when add() returns
        return result;
    }
}

public class VariableKinds {
    public static void main(String[] args) {
        Counter c1 = new Counter(5);
        Counter c2 = new Counter(10);
        System.out.println(c1.instanceCount);       // 5  (own copy)
        System.out.println(c2.instanceCount);       // 10 (own copy)
        System.out.println(Counter.totalObjects);   // 2  (shared, accessed with class name)
    }
}
```

## 5. Fractional types – how float and double are stored in memory

### 5.1 Layout of a float (32 bits)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/04_05_Primitive_Data_Types_Notes-03.png)

- **1 bit** stores the sign: 0 → positive, 1 → negative.
- **8 bits** store the exponent.
- **23 bits** store the mantissa (significant).

### 5.2 Example 1: `4.125f`

**Step 1 – convert to binary**
- The integer part: 4 → `100`.
- The fraction part 0.125, multiply by 2 again and again and note the integer part:
  - 0.125 × 2 = 0.25 → 0
  - 0.25 × 2 = 0.5 → 0
  - 0.5 × 2 = 1.00 → 1
- So 0.125 = `0.001`, and the binary equivalent of 4.125 = `100.001`.

**Step 2 – write it in the form (1.xxx) × 2^exponent**
- `100.001` → `1.00001 × 2^2` (since the base is binary, moving the point 2 places left adds 2 as the power of 2).

**Step 3 – add the bias to the exponent**
- The bias for a standard 32-bit single-precision float (IEEE 754) is 127.
- Formula: Bias = \(2^{e-1} - 1\), where e = 8 exponent bits (2⁸⁻¹ - 1 = 128 - 1 = 127).
- The bias for float is **127**, so exponent = 127 + 2 = **129**. Mantissa = `00001`.

**Step 4 – fill in the bits**

```
0 | 10000001 | 00001000000000000000000
^   ^            ^
sign  binary of 129 (exponent)   mantissa 00001, rest of the bits are empty (0)
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/04_05_Primitive_Data_Types_Notes-04.png)

**Converting back to float:** this is the reverse of the above process.

`(-1)^sign × (1 + mantissa) × 2^(exponent - 127)`

`(-1)^0 × (1 + 0.00001 in binary) × 2^(129-127) = 1 × (1 + 2^-5) × 2^2 = 1 × (1 + 0.03125) × 4 = 4.125`

### 5.3 Example 2: `0.7f`

**Step 1 – binary of 0.7**

| Multiply | Result | Bit |
|---|---|---|
| 0.7 × 2 | 1.4 | 1 |
| 0.4 × 2 | 0.8 | 0 |
| 0.8 × 2 | 1.6 | 1 |
| 0.6 × 2 | 1.2 | 1 |
| 0.2 × 2 | 0.4 | 0 |
| 0.4 × 2 | 0.8 | 0 |
| 0.8 × 2 | 1.6 | 1 |
| ... | | keeps repeating (0110 0110 ...) |

So the binary is `0.1011001100110 0110...` (it never ends).

**Step 2:** it becomes `1.0110 0110 0110... × 2^-1` (-1 since the point moved 1 place to the right).

**Step 3:** add the bias: -1 + 127 = **126**.

**Step 4 – assemble and store**

```
0 | 01111110 | 01100110011001100110011
sign  exponent (126)   mantissa (only 23 bits fit, the rest is cut off)
```

If we convert back to float:

`(-1)^0 × (1 + mantissa) × 2^(126-127)`

Mantissa = 1/2^2 + 1/2^3 + 1/2^6 + 1/2^7 + 1/2^10 + 1/2^11 + 1/2^14 + 1/2^15 + 1/2^18 + 1/2^19 + ... = 0.399414062 (the sum is cut off at 2^-19 here; with all 23 bits the stored value is a little closer to 0.7, 0.699999988...)

So `1 × (1 + 0.399414062) × 2^-1` = **0.699707031**

The value comes out **less than 0.7** when stored. That is why we generally use **BigDecimal** instead of float for exact values (money etc.).

This is the same for **double** as well, just that double is 64 bits.

```java
import java.math.BigDecimal;

public class FloatDemo {
    public static void main(String[] args) {
        float f = 4.125f;
        System.out.println(Integer.toBinaryString(Float.floatToIntBits(f)));
        // 1000000100001000000000000000000  (leading sign bit 0 is not printed)

        float x = 0.7f;
        System.out.println(new BigDecimal(x));   // 0.699999988079071044921875  (not exactly 0.7)

        System.out.println(0.1 + 0.2);                                       // 0.30000000000000004
        System.out.println(new BigDecimal("0.1").add(new BigDecimal("0.2")));  // 0.3
    }
}
```

**In simple words:** a float stores a number as sign, a power of two (the exponent) and the digits (the mantissa). Numbers like 4.125 are made only of powers of two (4 + 1/8) so they fit exactly. A number like 0.7 needs an endless binary fraction, which gets chopped after 23 bits, so you always get something very slightly off. For money, use `BigDecimal`.

---

<!-- nav -->
⬅ [02–03 How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02_03_How_Java_Program_Works_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [06 Java Variables – Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md) ➡
<!-- nav -->
