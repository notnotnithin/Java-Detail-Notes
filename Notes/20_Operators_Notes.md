# Operators in Java (Java #20)

<!-- nav -->
⬅ [19 Exception Handling in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/19_Exception_Handling_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [21 Control Flow Statements in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1lAMOdu4_4R4uiwE_h0dTaxMmrHwvLfhl/view?usp=drive_link

## 1. Basics

- **Operator:** indicates **what action to perform**.
- **Operand:** indicates **the items on which the action has to be applied**.
- **Expression:** consists of **1 or more operands and 0 or more operators**.

Example: `5 + 3`
- `5` and `3` are operands
- `+` is the operator
- `5 + 3` as a whole is called an expression

## 2. Categories of operators

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/20_Operators_Notes-01.png)

There are 7 categories of operators.

### 2.1 Arithmetic operators

- `/` (division)
- `-` (subtraction)
- `+` (addition)
- `%` (modulus)
- `*` (multiplication)

We already have information from mathematics of how arithmetic operators work.

```java
public class Main {
    public static void main(String[] args) {
        int division = 5 / 2;
        System.out.println(division);      // 2   (integer division drops the fraction)

        int mod = 5 % 2;
        System.out.println(mod);           // 1

        int sum = 3 + 4;
        System.out.println(sum);           // 7

        int subtract = 4 - 3;
        System.out.println(subtract);      // 1

        int multiply = 3 * 4;
        System.out.println(multiply);      // 12
    }
}
```

### 2.2 Relational operators

These **compare two operands' relation and return true or false**.

| Operator | Meaning |
|---|---|
| `==` | equals to |
| `!=` | not equals to |
| `>` | greater than |
| `<` | less than |
| `>=` | greater than or equals to |
| `<=` | less than or equals to |

```java
public class Main {
    public static void main(String[] args) {
        int a = 4;
        int b = 7;
        System.out.println(a == b);    // false
        System.out.println(a != b);    // true
        System.out.println(a > b);     // false
        System.out.println(a < b);     // true
        System.out.println(a >= b);    // false
        System.out.println(a <= b);    // true
    }
}
```

### 2.3 Logical operators

These **combine two or more conditions and return true or false**.

- `&&` (logical AND): returns true **only if all conditions are true**.
- `||` (logical OR): returns true **if at least one condition is true**.

```java
public class Main {
    public static void main(String[] args) {
        int a = 4;
        int b = 7;
        // AND operator
        System.out.println(a < 3 && a != b);    // false
        System.out.println(a > 3 && a != b);    // true
        // OR operator
        System.out.println(a < 3 || a != b);    // true
        System.out.println(a > 3 || a != b);    // true
    }
}
```

As seen, if one condition is false, `&&` will **not even evaluate the further conditions** (short-circuit). Similarly `||` stops as soon as one condition is true.

```java
int x = 0;
if (x != 0 && 10 / x > 1) {     // safe: 10 / x is never evaluated when x is 0
    System.out.println("big");
}
```

### 2.4 Unary operators

These require **only a single operand**.

- `++` (increment)
- `--` (decrement)
- `-` (unary minus)
- `+` (unary plus)
- `!` (logical NOT)

`++` and `--` can be used **before or after** the operand:
- `operand++` → **postfix increment**, `++operand` → **prefix increment**
- `operand--` → **postfix decrement**, `--operand` → **prefix decrement**

**Postfix** returns whatever the value is first and then increments / decrements the value.
**Prefix** first increments / decrements the value and then returns the value.

The logical NOT operator **reverses** the value: if the current value is true it changes it to false, and if false it changes it to true. Unary `+` and `-` make the value positive or negative.

```java
public class Main {
    public static void main(String[] args) {
        int a = 5;
        boolean flag = true;

        // Increment operator
        System.out.println(a++);     // 5   (prints 5, then a becomes 6)
        System.out.println(++a);     // 7   (a becomes 7, then prints)

        // Decrement operator
        System.out.println(a--);     // 7   (prints 7, then a becomes 6)
        System.out.println(--a);     // 5   (a becomes 5, then prints)

        // Logical NOT operator
        System.out.println(!flag);   // false

        // Unary minus operator
        System.out.println(-a);      // -5

        // Unary plus operator
        System.out.println(+a);      // 5
    }
}
```

### 2.5 Assignment operators

These are used to **assign a new value to the variable**: `=`, `+=`, `-=`, `*=`, `/=`, `%=`.

An assignment operator assigns a value (on the right side of the operator) to a variable (on the left side of the operator).

```java
public class Main {
    public static void main(String[] args) {
        int a = 5;
        int variable;

        variable = a;
        System.out.println(variable);     // 5

        variable = 0;
        variable += a;                    // variable = variable + a
        System.out.println(variable);     // 5

        variable -= 3;                    // variable = variable - 3
        System.out.println(variable);     // 2

        variable *= a;                    // variable = variable * a
        System.out.println(variable);     // 10

        variable /= a;                    // variable = variable / a
        System.out.println(variable);     // 2
    }
}
```

### 2.6 Bitwise operators

These **work on bits**, i.e. 1 and 0, and are very fast.

- `&` (bitwise AND)
- `|` (bitwise OR)
- `^` (bitwise XOR)
- `~` (bitwise NOT) (it can come under unary too)

| a | b | a & b | a \| b | a ^ b |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

```java
public class Main {
    public static void main(String[] args) {
        int a = 4;      // 100
        int b = 6;      // 110

        // Bitwise AND
        System.out.println(a & b);    // 4   (100)
        // Bitwise OR
        System.out.println(a | b);    // 6   (110)
        // Bitwise XOR
        System.out.println(a ^ b);    // 2   (010)
        // Bitwise NOT, bitwise complement of any integer n is -(n + 1)
        System.out.println(~a);       // -5
    }
}
```

**How does bitwise NOT work?**

It basically **reverses the bits**: 0 → 1 and 1 → 0.

Let's compute `~4` (NOT of 4). In Java numbers are signed, i.e. the Most Significant Bit (MSB) tells the sign of the number.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/20_Operators_Notes-02.png)

- Binary of 4 (using 4 bits, MSB first, weights 2^3 2^2 2^1 2^0): `0 1 0 0`. MSB is 0, so it is positive.
- NOT reverses all the bits, so `~4` is `1 0 1 1`.
- Since the MSB is 1 the result is negative, so the value of the MSB is negative (-2^3 = -8). Converting to decimal: `-8 + 0 + 2 + 1 = -5`.
- So `0100` → `~0100` = `1011`.
- We can calculate it directly using the formula **-(n + 1)**, so in our case it is -(4 + 1) = **-5**.

**How can we confirm -5 is 1011?** To get -5, we find its 2's complement. For 5, i.e. `0101`:
- 1st complement = `1010`
- 2nd complement = 1st complement + 1, i.e. `1010 + 1` = `1011`

So **bitwise NOT (bitwise complement) of any integer n is -(n + 1)**.

### 2.7 Bitwise shift operators

These are used to **shift the bits of a number left or right**.

- `<<` (signed left shift)
- `>>` (signed right shift)
- `>>>` (unsigned right shift)
- There is no unsigned left shift, as `<<` and `<<<` would be equal.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/20_Operators_Notes-03.png)

**`>>` signed right shift** fills the most significant bit with the **sign of the number**.
- `11000110 >> 1` = `11100011` (the bits shift right, and the MSB is added as the same sign as the original number, 1)
- `01000110 >> 1` = `00100011` (MSB added as 0, the sign of the original number)

**`>>>` unsigned right shift** fills the MSB with **0**.
- `11000110 >>> 1` = `01100011` (MSB filled with 0)
- `01000110 >>> 1` = `00100011` (MSB added as 0)

**Left shift:** the LSB (least significant bit) is always filled with 0.
- **Left shift once doubles the number.**
- **Right shift once halves the number.**
- There is no sense of `<<<` as the LSB doesn't have any sign.

```java
public class Main {
    public static void main(String[] args) {
        int a = 4;

        // left shift
        System.out.println(a << 1);     // 8
        System.out.println(a << 2);     // 16

        // right shift
        System.out.println(a >> 1);     // 2
        System.out.println(a >> 2);     // 1

        // signed vs unsigned right shift on a negative number
        int n = -8;
        System.out.println(n >> 1);     // -4          (sign kept)
        System.out.println(n >>> 28);   // 15          (zeros come in from the left)
    }
}
```

### 2.8 Ternary operator

It mimics the **if / else** condition. It evaluates the condition: if it is true it executes the first expression, otherwise it executes the second expression.

`(condition) ? expression1 : expression2`

```java
public class Main {
    public static void main(String[] args) {
        int a = 4;
        int b = 5;

        int maxValue = (a > b) ? a : b;
        System.out.println(maxValue);       // 5
    }
}
```

### 2.9 Type comparison operator (`instanceof`)

It is used to do the **type check**, whether a particular object is of a certain class or not.

```java
public class ParentClass { }
public class ChildClass1 extends ParentClass { }
public class ChildClass2 extends ParentClass { }
```

```java
public class Main {
    public static void main(String[] args) {
        ParentClass obj = new ChildClass2();
        System.out.println(obj instanceof ChildClass2);    // true
        System.out.println(obj instanceof ChildClass1);    // false

        ChildClass1 childObj = new ChildClass1();
        System.out.println(childObj instanceof ParentClass);   // true

        String val = "hello";
        System.out.println(val instanceof String);             // true

        Object unknownObject = new RandomClass();
        System.out.println(unknownObject instanceof ChildClass2);   // false
    }
}
```

It returns true when we perform the type check of an object of a child class with its parent class.

## 3. Operator precedence

**Associativity:** if 2 operators have the same precedence, then it is evaluated based on its associativity (left to right or right to left).

Priority from high to low:

| Operators | Precedence | Associativity |
|---|---|---|
| Parentheses | `()`, `[]` | Left to right |
| Unary: postfix | `expr++`, `expr--` | Left to right |
| Unary: prefix | `++expr`, `--expr`, `+expr`, `-expr`, `~`, `!` | Right to left |
| Multiplicative | `*`, `/`, `%` | Left to right |
| Additive | `+`, `-` | Left to right |
| Bitwise shift | `<<`, `>>`, `>>>` | Left to right |
| Relational | `<`, `>`, `<=`, `>=`, `instanceof` | Left to right |
| Equality | `==`, `!=` | Left to right |
| Bitwise AND | `&` | Left to right |
| Bitwise XOR | `^` | Left to right |
| Bitwise OR | `\|` | Left to right |
| Logical AND | `&&` | Left to right |
| Logical OR | `\|\|` | Left to right |
| Ternary | `?:` | Right to left |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, `%=`, `&=`, `^=`, `\|=`, `<<=`, `>>=`, `>>>=` | Right to left |

**Let's solve an example expression.** `int a = 4;` Solve `a = a + a++ + ++a * --a + a--`

Now replace the operands with values (evaluating left to right, the unary ones update `a` as they go):

| Operand | Value used | `a` afterwards |
|---|---|---|
| `a` | 4 | 4 |
| `a++` | 4 | 5 |
| `++a` | 6 | 6 |
| `--a` | 5 | 5 |
| `a--` | 5 | 4 |

So `a = 4 + 4 + 6 * 5 + 5` → `a = 4 + 4 + 30 + 5` → `a = 43`.

```java
public class PrecedenceDemo {
    public static void main(String[] args) {
        int a = 4;
        a = a + a++ + ++a * --a + a--;
        System.out.println(a);          // 43
    }
}
```

**In simple words:** `*` binds tighter than `+`, so `6 * 5` is done first. Prefix and postfix `++`/`--` change the variable as the expression is read left to right: a prefix gives the new value, a postfix gives the old value. When in doubt, use brackets.

---

<!-- nav -->
⬅ [19 Exception Handling in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/19_Exception_Handling_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [21 Control Flow Statements in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md) ➡
<!-- nav -->
