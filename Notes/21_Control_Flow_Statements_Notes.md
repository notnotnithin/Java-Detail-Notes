# Control Flow Statements in Java (Java #21)

<!-- nav -->
⬅ [20 Operators in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20_Operators_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [22–23–24 Java Collections Framework – Part 1, 2 and 3](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1C8YexhwkW_Z11g4mqbqhNoQROFvK3pqm/view?usp=drive_link

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/21_Control_Flow_Statements_Notes-01.png)

Control flow statements are of 3 kinds:
- **Decision making statements:** if then, if-else, if-else-if ladder, nested-if, switch statement, switch expression
- **Iterative statements:** for loop, while loop, do-while loop, for-each loop
- **Branching statements:** break, continue

**In simple words:** by default Java runs code top to bottom. These statements let you choose a path (decision), repeat a block (iteration), or jump out of or skip part of a loop (branching).

# Part A – Decision making statements

## 1. If then (simple if)

If the condition is true, the if-block will get executed.

```java
if (booleanCondition) {
    // code here gets executed when the condition is true
}
```

```java
public class Main {
    public static void main(String[] args) {
        int val = 10;

        if (val > 8) {
            System.out.println("only get executes when val is greater than 8");
        }
        System.out.println("this code will executes, even if val is less than 8");
    }
}
// Output:
// only get executes when val is greater than 8
// this code will executes, even if val is less than 8
```

## 2. If-else

If the condition is true, the if-block will get executed, else if the condition is false, the else-block will get executed.

```java
public class Main {
    public static void main(String[] args) {
        int val = 7;

        if (val > 8) {
            System.out.println("only get executes when val is greater than 8");
        } else {
            System.out.println("this code will executes, if val is less than or equals to 8");
        }
        System.out.println("this code will executes, no matter condition is true or false");
    }
}
// Output:
// this code will executes, if val is less than or equals to 8
// this code will executes, no matter condition is true or false
```

## 3. If-else-if ladder

It contains an if-statement with multiple (a chain of) else-if statements. It **evaluates the condition from the top and goes down, and the moment any condition gets true, its block will get executed** (the rest are skipped).

```java
public class Main {
    public static void main(String[] args) {
        int val = 13;

        if (val == 1) {
            System.out.println("val is 1");
        } else if (val == 2) {
            System.out.println("val is 2");
        } else if (val == 3) {
            System.out.println("val is 3");
        } else {
            System.out.println("val is: " + val);
        }

        System.out.println("this code will executes anyhow");
    }
}
// Output:
// val is: 13
// this code will executes anyhow
```

## 4. Nested-if statement

An if-else statement within an if-block or else-block.

```java
public class Main {
    public static void main(String[] args) {
        int val = 13;

        if (val > 8) {
            System.out.println("value is greater than 8");

            if (val < 15) {
                System.out.println("value is greater than 8 but less than 15");
            } else {
                System.out.println("value is greater than 15");
            }
        } else {
            System.out.println("value is less than equal to 8");
        }

        System.out.println("this code will executes anyhow");
    }
}
// Output:
// value is greater than 8
// value is greater than 8 but less than 15
// this code will executes anyhow
```

## 5. Switch statement

It is similar to an **if-else-if ladder**: based on the condition, a particular block will get executed out of many alternatives.

**Syntax:**

```java
switch (expression) {
    case value_1:
        // code statements
        break;
    case value_2:
        // code statements
        break;
    // ...
    case value_N:
        // code statements
        break;
    default:
        // default statements
        break;          // (optional)
}
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/21_Control_Flow_Statements_Notes-02.png)

```java
public class Main {
    public static void main(String[] args) {
        int a = 1;
        int b = 2;

        switch (a + b) {
            case 1:
                System.out.println("a+b is 1");
                break;
            case 2:
                System.out.println("a+b is 2");
                break;
            case 3:
                System.out.println("a+b is 3");
                break;
            default:
                System.out.println(a + b);
        }
    }
}
// Output: a+b is 3
```

**Without a `break` statement** the execution falls through into the next cases:

```java
switch (a + b) {
    case 1:
        System.out.println("a+b is 1");
        break;
    case 2:
        System.out.println("a+b is 2");
        break;
    case 3:
        System.out.println("a+b is 3");     // no break here: falls through
    case 4:
        System.out.println("a+b is 4");     // no break here: falls through
    default:
        System.out.println(a + b);
}
// Output:
// a+b is 3
// a+b is 4
// 3
```

The `default` case can also sit in the middle (it runs only when nothing matches, and falls through if there is no `break`):

```java
switch (a + b) {
    case 1:
        System.out.println("a+b is 1");
        break;
    default:
        System.out.println(a + b);
    case 2:
        System.out.println("a+b is 2");
        break;
    case 3:
        System.out.println("a+b is 3");
    case 4:
        System.out.println("a+b is 4");
}
// with a+b = 3 the output is:
// a+b is 3
// a+b is 4
// with a+b = 10 (nothing matches, default runs, then falls into case 2):
// 10
// a+b is 2
```

**Switch with strings and multiple labels:**

```java
String month = "March";
switch (month) {
    case "January":
    case "February":
    case "March":
        System.out.println("month value is in Q1");
        break;
    case "April":
    case "May":
    case "June":
        System.out.println("month value is in Q2");
        break;
    default:
        System.out.println("month value is in Q3 or Q4");
}
// month value is in Q1

// the same with multiple labels in one case
switch (month) {
    case "January", "February", "March":
        System.out.println("month value is in Q1");
        break;
    case "April", "May", "June":
        System.out.println("month value is in Q2");
        break;
    default:
        System.out.println("month value is in Q3 or Q4");
}
```

### Few things we need to take care of

1. **Two cases cannot have the same value.**
2. The switch expression data type and the case values / constant data type should be the same.
3. The case value should be either a **LITERAL or a CONSTANT**.

```java
int value = 1;
switch (2 + 1 - 2) {
    case value:            // compile error: constant expression required
        System.out.println("some code here");
        break;
    default:
        System.out.println("default code here");
}

final int value2 = 1;
switch (2 + 1 - 2) {
    case value2:           // OK: a final variable is a constant
        System.out.println("some code here");
        break;
    default:
        System.out.println("default code here");
}
```

4. **All use cases need not be handled** (in a switch statement, no `default` is required):

```java
enum Day { MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY }

public static void main(String[] args) {
    Day dayEnumVal = Day.FRIDAY;
    int outputValue = 0;

    switch (dayEnumVal) {
        case MONDAY:    outputValue = 1; break;
        case TUESDAY:   outputValue = 2; break;
        case WEDNESDAY: outputValue = 3; break;
        case THURSDAY:  outputValue = 4; break;
    }
    System.out.println(outputValue);     // 0 : FRIDAY matches nothing and there is no default
}
```

5. **Nested switch statement is possible:**

```java
Day dayEnumVal = Day.MONDAY;
int outputValue = 0;

switch (dayEnumVal) {
    case MONDAY:
        outputValue = 1;
        switch (outputValue) {                       // switch inside a case
            case 1:
                System.out.println("output value:" + 1);
                break;
            case 2:
                System.out.println("output value:" + 2);
                break;
            default:
                System.out.println("output value:" + outputValue);
        }
        break;
    case TUESDAY:   outputValue = 2; break;
    case WEDNESDAY: outputValue = 3; break;
    case THURSDAY:  outputValue = 4; break;
}
System.out.println(outputValue);
// Output:
// output value:1
// 1
```

6. **Supported data types:**
   - 4 primitive types: `int`, `short`, `byte`, `char`
   - Wrapper types of the above primitive data types, i.e. `Integer`, `Short`, `Byte`, `Character`
   - `enum`
   - `String`

7. **`return` is not possible within a switch case** when the switch is used as an expression (the value of the switch expression). A switch expression is a value, so you cannot `return` out of it:

```java
String day = "";
int val = 1;
String outputVal = switch (val) {
    case 1:
        return "One";            // compile error: return outside of enclosing switch expression
};
System.out.println(day);
```

## 6. Switch expression (Java 14)

A switch **expression** gives a value. There are 2 ways to do it:
1. Using the **`case N ->`** label.
2. Using the **`yield`** statement.

### Use of `case N ->`

```java
public class Main {
    public static void main(String[] args) {
        String day = "";
        int val = 1;
        String outputVal = switch (val) {
            case 1 -> "One";
            case 2 -> "Two";
            default -> "None";
        };
        System.out.println(outputVal);       // One
    }
}
```

1. **All possible use cases need to be handled** for the expression (compile error: "'switch' expression does not cover all possible input values", so add a `default` branch).

```java
String outputVal = switch (val) {
    case 1 -> "One";
    case 2 -> "Two";
};                                           // compile error: no default
```

2. Using this `->` we **cannot have a block of statements**. If we want a block of statements and then return the value, we need to use **`yield`**.

### Use of `yield`

```java
public class Main {
    public static void main(String[] args) {
        String day = "";
        int val = 1;
        String outputVal = switch (val) {
            case 1 -> {
                // some code logic here
                yield "One";
            }
            case 2 -> {
                // some code logic here
                yield "Two";
            }
            default -> "None";
        };

        System.out.println(outputVal);       // One
    }
}
```

(Switch expressions are covered in more detail in [42 Switch Expression](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/42_Switch_Expression_Notes.md).)

# Part B – Iterative statements

## 7. For loop

```java
for (initialization of variable; condition check; increment/decrement of variable) {
    // statement block
}
```

```java
public class Main {
    public static void main(String[] args) {
        for (int val = 1; val <= 10; val++) {
            System.out.println(val);
        }
    }
}
// Output: 1 2 3 4 5 6 7 8 9 10 (each on its own line)
```

Nested for loop:

```java
public class Main {
    public static void main(String[] args) {
        for (int x = 1; x <= 3; x++) {
            for (int y = 1; y <= 3; y++) {
                System.out.println("x=" + x + " : y=" + y);
            }
        }
    }
}
// Output:
// x=1 : y=1, x=1 : y=2, x=1 : y=3
// x=2 : y=1, x=2 : y=2, x=2 : y=3
// x=3 : y=1, x=3 : y=2, x=3 : y=3
```

## 8. While loop

```java
Initialize variable;
while (condition check) {
    // block of statements
    // increment/decrement variable
}
```

```java
public class Main {
    public static void main(String[] args) {
        int val = 1;
        while (val <= 5) {
            System.out.println(val);
            val++;
        }
    }
}
// Output: 1 2 3 4 5
```

## 9. Do-while loop

The body runs **first** and the condition is checked **after**, so the body runs **at least once**.

```java
Initialize variable;
do {
    // block of statements
    // increment/decrement variable
} while (condition check);
```

```java
public class Main {
    public static void main(String[] args) {
        int val = 1;
        do {
            System.out.println(val);
            val++;
        } while (val <= 5);
    }
}
// Output: 1 2 3 4 5

int x = 10;
do {
    System.out.println("runs once even though 10 <= 5 is false");
    x++;
} while (x <= 5);
```

## 10. For-each loop

```java
public class Main {
    public static void main(String[] args) {
        int valArray[] = {1, 2, 3, 4, 5};

        for (int val : valArray) {
            System.out.println(val);
        }
    }
}
// Output: 1 2 3 4 5
```

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/21_Control_Flow_Statements_Notes-03.png)

# Part C – Branching statements

## 11. break statement

`break` **ends the loop (or the switch) immediately.**

```java
public class Main {
    public static void main(String[] args) {
        for (int val = 1; val <= 10; val++) {
            if (val == 3) {
                break;
            }
            System.out.println(val);
        }
    }
}
// Output:
// 1
// 2
```

`break` in a nested loop only ends the **inner** loop:

```java
public class Main {
    public static void main(String[] args) {
        for (int outerLoop = 1; outerLoop <= 5; outerLoop++)
            for (int innerLoop = 1; innerLoop <= 5; innerLoop++) {

                if (innerLoop == 2) {
                    break;
                }
                System.out.println(outerLoop + "," + innerLoop);
            }
    }
}
// Output:
// 1,1
// 2,1
// 3,1
// 4,1
// 5,1
```

## 12. continue statement

`continue` **skips the rest of the current iteration** and goes to the next one.

```java
public class Main {
    public static void main(String[] args) {
        for (int val = 1; val <= 10; val++) {
            if (val == 3) {
                continue;
            }
            System.out.println(val);
        }
    }
}
// Output: 1 2 4 5 6 7 8 9 10   (3 is skipped)
```

**In simple words:** `break` = "stop the whole loop now". `continue` = "skip just this round and carry on". `while` checks first, `do-while` runs once and then checks.

---

<!-- nav -->
⬅ [20 Operators in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/20_Operators_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [22–23–24 Java Collections Framework – Part 1, 2 and 3](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md) ➡
<!-- nav -->
