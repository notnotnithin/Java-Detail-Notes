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

### 5.1 The big idea: scientific notation, but in binary

In school we write big or small numbers in **scientific notation**: one digit before the point, times a power of 10.

```
4125     = 4.125 × 10^3
0.00071  = 7.1   × 10^-4
```

A `float` / `double` does **exactly the same thing in base 2** (binary). Every number except 0 can be written as:

```
1.something × 2^exponent
```

In binary the only non-zero digit is `1`, so the digit before the point is **always 1**. Since it is always 1, Java **does not store it** (it is called the **hidden bit** or **implicit leading 1**). That gives one extra bit of precision for free.

So to store any fractional number, Java needs only **3 things**:

1. the **sign** (positive or negative),
2. the **exponent** (the power of 2),
3. the **mantissa** (the "something" after the point, also called the **significand** or **fraction**).

This storage format is the international standard **IEEE 754**, the same on every CPU.

### 5.2 Layout of a float (32 bits) and a double (64 bits)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/04_05_Primitive_Data_Types_Notes-03.png)

- **1 bit** stores the sign: 0 → positive, 1 → negative.
- **8 bits** store the exponent.
- **23 bits** store the mantissa (significant).

| | `float` (single precision) | `double` (double precision) |
|---|---|---|
| Total size | 32 bits | 64 bits |
| Sign | 1 bit | 1 bit |
| Exponent | 8 bits | 11 bits |
| Mantissa | 23 bits (+ 1 hidden bit = 24) | 52 bits (+ 1 hidden bit = 53) |
| Bias | 127 | 1023 |
| Precision | about 7 decimal digits | about 15–16 decimal digits |

### 5.3 Binary fractions: what the digits after the point mean

In decimal, each place after the point is worth **1/10 of the previous one**:

```
0.125 (decimal) = 1/10 + 2/100 + 5/1000
```

In binary, each place after the point is worth **half of the previous one**:

| Position after the point | 1st | 2nd | 3rd | 4th | 5th | 6th |
|---|---|---|---|---|---|---|
| Worth | 1/2 = 2^-1 | 1/4 = 2^-2 | 1/8 = 2^-3 | 1/16 = 2^-4 | 1/32 = 2^-5 | 1/64 = 2^-6 |
| In decimal | 0.5 | 0.25 | 0.125 | 0.0625 | 0.03125 | 0.015625 |

Examples:
- `0.1` (binary) = 1/2 = **0.5**
- `0.101` (binary) = 1/2 + 1/8 = **0.625**
- `0.001` (binary) = 1/8 = **0.125**

**How to convert a decimal fraction to binary (the "multiply by 2" trick):** keep multiplying the fraction by 2. Each time, the integer part (0 or 1) is the next binary digit, and you continue with what is left after the point.

**Why it works:** multiplying by 2 shifts the binary point **one place to the right** (just like multiplying by 10 shifts the decimal point). So the digit that just crossed over to the left of the point is exactly the next binary digit.

```
0.125 × 2 = 0.25  → 0
0.25  × 2 = 0.5   → 0
0.5   × 2 = 1.0   → 1   (fraction left is 0, so stop)

0.125 = 0.001 (binary)   → check: 1/8 = 0.125 ✔
```

### 5.4 The exponent and the bias (why and how)

**The problem:** the exponent can be **positive** (4.125 = 1.00001 × 2^**2**) or **negative** (0.7 = 1.0110... × 2^**-1**). But the 8 exponent bits are stored as a **plain unsigned number from 0 to 255**. There is no room for a sign of its own.

**The solution, the bias:** add a fixed number (the **bias**) to the real exponent before storing it, so it always becomes positive. When reading, subtract the bias again.

```
stored exponent = real exponent + bias
real exponent   = stored exponent - bias
```

**Bias formula:**

```
bias = 2^(k - 1) - 1        where k = number of exponent bits

float  : k = 8   →  2^7  - 1 = 128  - 1 = 127
double : k = 11  →  2^10 - 1 = 1024 - 1 = 1023
```

**Why this formula?** k bits can hold 2^k values (8 bits → 0 to 255). `2^(k-1) - 1` is simply the **middle** of that range (255 / 2 ≈ 127). Putting the zero point in the middle gives about half the stored values to negative exponents (small numbers) and half to positive exponents (big numbers).

**Two stored values are reserved** for special cases:

| Stored exponent bits | Meaning |
|---|---|
| `00000000` (0) | the number **0** and very tiny "subnormal" numbers |
| `11111111` (255) | **Infinity** and **NaN** (Not a Number) |
| `00000001` to `11111110` (1 to 254) | normal numbers → real exponent **-126 to +127** |

**Examples (float, bias 127):**

| Number | Written as 1.x × 2^e | Real exponent e | Stored = e + 127 | 8 exponent bits |
|---|---|---|---|---|
| 1.0 | 1.0 × 2^0 | 0 | 127 | `01111111` |
| 4.125 | 1.00001 × 2^2 | 2 | 129 | `10000001` |
| -6.5 | -1.101 × 2^2 | 2 | 129 | `10000001` |
| 0.7 | 1.0110 0110... × 2^-1 | -1 | 126 | `01111110` |

**Limits that come straight from the bias:**
- Largest exponent: stored 254 → 254 - 127 = **+127**. The biggest float is just under 2 × 2^127 ≈ **3.4 × 10^38** (`Float.MAX_VALUE`).
- Smallest normal exponent: stored 1 → 1 - 127 = **-126**. 2^-126 ≈ **1.18 × 10^-38** (`Float.MIN_NORMAL`).
- These are exactly `Float.MAX_EXPONENT` (127) and `Float.MIN_EXPONENT` (-126). For double they are 1023 and -1022.

**Bonus, why a bias and not 2's complement?** With a bias, a bigger stored exponent always means a bigger number. So the CPU can compare two positive floats almost like two plain integers, which is fast.

### 5.5 The formula to convert the bits back into a number

```
value = (-1)^sign × (1 + mantissa / 2^23) × 2^(stored exponent - 127)        float
value = (-1)^sign × (1 + mantissa / 2^52) × 2^(stored exponent - 1023)       double
```

Piece by piece:
- `(-1)^sign`: sign 0 → (-1)^0 = **+1**, sign 1 → (-1)^1 = **-1**.
- `1 + ...`: adds back the **hidden 1** that was not stored.
- `mantissa / 2^23`: read the 23 mantissa bits as a whole number and divide by 2^23 = 8,388,608. This gives the fraction after the point. (It is the same as adding the place values 1/2, 1/4, 1/8 ... of each `1` bit.)
- `2^(stored exponent - 127)`: removes the bias to get the real power of 2.

### 5.6 Example 1: `4.125f`

**Step 1 – convert to binary**
- The integer part: 4 → `100`.
- The fraction part 0.125, multiply by 2 again and again and note the integer part:
  - 0.125 × 2 = 0.25 → 0
  - 0.25 × 2 = 0.5 → 0
  - 0.5 × 2 = 1.00 → 1
- So 0.125 = `0.001`, and the binary equivalent of 4.125 = `100.001`.

**Step 2 – write it in the form (1.xxx) × 2^exponent**
- `100.001` → `1.00001 × 2^2` (since the base is binary, moving the point 2 places left adds 2 as the power of 2).
- Check: 1.00001 (binary) × 4 = 100.001 (binary) ✔

**Step 3 – add the bias to the exponent**
- Real exponent = 2. Bias for float = 127.
- Stored exponent = 2 + 127 = **129** = `10000001` (128 + 1).
- Mantissa = the bits after the point: `00001` (the leading 1 is hidden, not stored).

**Step 4 – fill in the bits**

```
0 | 10000001 | 00001000000000000000000
^   ^            ^
sign  binary of 129 (exponent)   mantissa 00001, rest of the bits are empty (0)
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/04_05_Primitive_Data_Types_Notes-04.png)

**Proof – convert back with the formula:**
- sign = 0 → (-1)^0 = 1
- mantissa bits `00001000...0` → only the 5th bit after the point is 1 → 2^-5 = 1/32 = **0.03125**
  (as a whole number the 23 bits are 262,144, and 262,144 / 8,388,608 = 0.03125, same answer)
- exponent = 129 - 127 = 2 → 2^2 = 4

`1 × (1 + 0.03125) × 4 = 1.03125 × 4 = 4.125` ✔ **exact**, because 4.125 = 4 + 1/8 is made only of powers of 2.

### 5.7 Example 2: `0.7f` (a number that cannot be stored exactly)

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

So the binary is `0.1011001100110 0110...` (it never ends, because we are back at 0.4 again and the loop repeats forever).

**Step 2:** it becomes `1.0110 0110 0110... × 2^-1` (-1 since the point moved 1 place to the right).

**Step 3:** add the bias: -1 + 127 = **126** = `01111110`.

**Step 4 – assemble and store**

```
0 | 01111110 | 01100110011001100110011
sign  exponent (126)   mantissa (only 23 bits fit, the rest is cut off)
```

The bits that did not fit start with `0011...`, which is less than half of the last kept bit, so IEEE 754 **rounds down** (keeps the 23 bits as they are).

**Proof – convert back with the formula:**
- sign = 0 → 1
- mantissa bits `01100110011001100110011` as a whole number = 3,355,443
  → 3,355,443 / 8,388,608 = **0.39999997615814208984375** (a hair less than 0.4)
- exponent = 126 - 127 = -1 → 2^-1 = 0.5

`1 × (1 + 0.39999997615814208984375) × 0.5 = 0.699999988079071044921875`

The value comes out **slightly less than 0.7** when stored. That is why we generally use **BigDecimal** instead of float for exact values (money etc.).

This is the same for **double** as well, just that double is 64 bits. It keeps 52 mantissa bits, so the error is much smaller, but 0.7 is still not exact (`0.6999999999999999555910790149937...`).

### 5.8 Example 3: `-6.5f` (the sign bit)

1. Binary: 6 = `110`, 0.5 = `0.1` → 6.5 = `110.1`
2. Normalise: `110.1` = `1.101 × 2^2`
3. Exponent: 2 + 127 = 129 = `10000001`. Mantissa: `101` followed by zeros.
4. Negative, so sign = 1.

```
1 | 10000001 | 10100000000000000000000
```

**Proof:** mantissa `101000...` = 1/2 + 1/8 = 0.625 → `(-1)^1 × (1 + 0.625) × 2^2 = -1 × 1.625 × 4 = -6.5` ✔

Notice that -6.5 and +6.5 differ **only in the first bit**. The exponent and mantissa are identical.

### 5.9 Proof in Java: pull the 3 parts out of the real bits

`Float.floatToIntBits(f)` gives the exact 32 bits Java stored. Shifting (`>>>`) and masking (`&`) splits them into sign, exponent and mantissa, and the formula rebuilds the number:

```java
public class FloatBits {
    static void show(float f) {
        int bits = Float.floatToIntBits(f);                 // the raw 32 bits
        int sign     = (bits >>> 31) & 0x1;                 // 1 bit
        int exponent = (bits >>> 23) & 0xFF;                // 8 bits
        int mantissa =  bits         & 0x7FFFFF;            // 23 bits

        String all = String.format("%32s", Integer.toBinaryString(bits)).replace(' ', '0');
        System.out.println(f + " -> " + all.charAt(0) + " | " + all.substring(1, 9) + " | " + all.substring(9));
        System.out.println("  sign = " + sign + ", stored exponent = " + exponent
                + ", real exponent = " + exponent + " - 127 = " + (exponent - 127)
                + ", mantissa = " + mantissa);

        // rebuild the number with the formula: (-1)^sign x (1 + mantissa / 2^23) x 2^(exponent - 127)
        double rebuilt = Math.pow(-1, sign) * (1 + mantissa / Math.pow(2, 23)) * Math.pow(2, exponent - 127);
        System.out.println("  rebuilt = " + new java.math.BigDecimal(rebuilt));
    }

    public static void main(String[] args) {
        show(4.125f);
        show(0.7f);
        show(-6.5f);
        show(1.0f);
    }
}
```

Output (from a real run):

```
4.125 -> 0 | 10000001 | 00001000000000000000000
  sign = 0, stored exponent = 129, real exponent = 129 - 127 = 2, mantissa = 262144
  rebuilt = 4.125
0.7 -> 0 | 01111110 | 01100110011001100110011
  sign = 0, stored exponent = 126, real exponent = 126 - 127 = -1, mantissa = 3355443
  rebuilt = 0.699999988079071044921875
-6.5 -> 1 | 10000001 | 10100000000000000000000
  sign = 1, stored exponent = 129, real exponent = 129 - 127 = 2, mantissa = 5242880
  rebuilt = -6.5
1.0 -> 0 | 01111111 | 00000000000000000000000
  sign = 0, stored exponent = 127, real exponent = 127 - 127 = 0, mantissa = 0
  rebuilt = 1
```

Every line matches the hand calculations above.

### 5.10 What this means in everyday code

- **Precision:** the gap between 1.0 and the next possible float is 2^-23 ≈ 0.00000012 (`Math.ulp(1.0f)`), so a float is good for about **7 digits**. For double the gap is 2^-52 ≈ 0.0000000000000002, about **15–16 digits**.
- **Never compare decimals with `==`.** `0.7f == 0.7` is `false`, because the float and the double are two *different* approximations of 0.7.
- **Use `BigDecimal` (created from a String) for money** and anything that must be exact.

```java
import java.math.BigDecimal;

public class FloatDemo {
    public static void main(String[] args) {
        float f = 4.125f;
        System.out.println(Integer.toBinaryString(Float.floatToIntBits(f)));
        // 1000000100001000000000000000000  (leading sign bit 0 is not printed)

        float x = 0.7f;
        System.out.println(new BigDecimal(x));   // 0.699999988079071044921875  (not exactly 0.7)
        System.out.println(0.7f == 0.7);         // false (float and double approximations differ)

        System.out.println(0.1 + 0.2);                                       // 0.30000000000000004
        System.out.println(new BigDecimal("0.1").add(new BigDecimal("0.2")));  // 0.3
    }
}
```

**In simple words:** a float stores a number as sign, a power of two (the exponent) and the digits (the mantissa). The leading `1` is never stored because it is always there. The exponent is stored with 127 added (the bias) so negative powers fit into plain unsigned bits, and 127 is subtracted again when reading. Numbers like 4.125 are made only of powers of two (4 + 1/8) so they fit exactly. A number like 0.7 needs an endless binary fraction, which gets chopped after 23 bits, so you always get something very slightly off. For money, use `BigDecimal`.

---

<!-- nav -->
⬅ [02–03 How a Java Program Works](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/02_03_How_Java_Program_Works_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [06 Java Variables – Reference (Non-Primitive) Data Types in Depth](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/06_Reference_Data_Types_Notes.md) ➡
<!-- nav -->
