# Java 14: Switch Expression and Enhancements (Java #42)

<!-- nav -->
⬅ [41 Java 17: Sealed Classes and Interfaces](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [43 Java 16: Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/17jEt2f60PahuVWqU-kipke-itwJCrcA0/view?usp=drive_link

We have already covered the switch statement in [21 Control Flow Statements](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md). Here we see what Java 14 changed.

## 1. The classic way of writing a switch statement

```java
enum Days {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY;
}

// Switch statement
Days day = Days.FRIDAY;

switch (day) {
    case MONDAY:
        System.out.println(6);        // no of characters in "Monday"
        break;
    case TUESDAY:
        System.out.println(7);
        break;
    case WEDNESDAY:
        System.out.println(9);
        break;
    case THURSDAY:
        System.out.println(8);
        break;
    case FRIDAY:
        System.out.println(6);
        break;
    case SATURDAY:
        System.out.println(8);
        break;
    case SUNDAY:
        System.out.println(6);
        break;
}
```

or, grouping the cases that do the same thing by stacking them:

```java
switch (day) {
    case MONDAY:
    case FRIDAY:
    case SUNDAY:
        System.out.println(6);
        break;
    case TUESDAY:
        System.out.println(7);
        break;
    case THURSDAY:
    case SATURDAY:
        System.out.println(8);
        break;
    case WEDNESDAY:
        System.out.println(9);
        break;
}
```

There are many problems with the old switch statement. Let us see them one by one and how the Java 14 switch features resolved them.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/42_Switch_Expression_Notes-01.png)

## 2. 1st problem: multiple lines of case stacking

**Old switch statement:** each case needs its own line (see the stacked version above).

**Java 14 switch:** comma separated case grouping.

```java
Days day = Days.FRIDAY;

switch (day) {
    case MONDAY, FRIDAY, SUNDAY:
        System.out.println(6);
        break;
    case TUESDAY:
        System.out.println(7);
        break;
    case THURSDAY, SATURDAY:
        System.out.println(8);
        break;
    case WEDNESDAY:
        System.out.println(9);
        break;
}
```

## 3. 2nd problem: fall through by default

**Old switch statement:** if a `break` is missed, execution **falls back into the next case** and runs that too.

```java
switch (day) {
    case MONDAY:
    case FRIDAY:
    case SUNDAY:
        System.out.println(6);          // missed "break"
    case TUESDAY:
        System.out.println(7);
        break;
    // ...
}
```

Output for `FRIDAY`:

```
6
7
```

Because the `break` is missing, it falls to the next case and executes that also.

**Java 14 switch:** a new form of switch label, **`case L ->`**, tells that **only the code to the right of the label needs to be executed** if the label is matched. **No need to add `break` for each case now.**

```java
Days day = Days.FRIDAY;

switch (day) {
    case MONDAY, FRIDAY, SUNDAY -> System.out.println(6);
    case TUESDAY                -> System.out.println(7);
    case THURSDAY, SATURDAY     -> System.out.println(8);
    case WEDNESDAY              -> System.out.println(9);
}
```

## 4. 3rd problem: no value return

**Old switch statement:** to get a result out, we have to assign to a variable declared outside.

```java
Days day = Days.FRIDAY;
int count = 0;
switch (day) {
    case MONDAY:
    case FRIDAY:
    case SUNDAY:
        count = 6;
        break;
    case TUESDAY:
        count = 7;
        break;
    case THURSDAY:
    case SATURDAY:
        count = 8;
        break;
    case WEDNESDAY:
        count = 9;
        break;
}

System.out.println(count);
```

**Java 14 switch:** it **can be used as an expression**.

**If there is only 1 statement:**

```java
Days day = Days.FRIDAY;

int count = switch (day) {
    case MONDAY, FRIDAY, SUNDAY -> 6;
    case TUESDAY                -> 7;
    case THURSDAY, SATURDAY     -> 8;
    case WEDNESDAY              -> 9;
};   // semicolon required here (end of assignment statement)

System.out.println(count);
```

**If there is a block, we can use `yield`:**

```java
int count = switch (day) {
    case MONDAY, FRIDAY, SUNDAY -> {

        if (day == Days.SUNDAY) {
            throw new IllegalArgumentException("Sunday is holiday");
        }
        yield 6;
    }
    case TUESDAY            -> 7;
    case THURSDAY, SATURDAY -> 8;
    case WEDNESDAY          -> 9;
};   // semicolon required here (end of assignment statement)

System.out.println(count);
```

## 5. 4th problem: no exhaustiveness check

**Old switch statement:** the compiler **does not force us to cover all values.**

```java
Days day = Days.FRIDAY;
int count = 0;
switch (day) {
    case MONDAY:
        count = 6;
        break;
    case TUESDAY:
        count = 7;
        break;
}
System.out.println(count);
```

If you run this code you will see the output `0`, as `Days.FRIDAY` is not matched with any case.

**Java 14 switch:** when we use **switch as an expression, the compiler forces us to cover all the cases.**

```java
int count = switch (day) {
    case MONDAY    -> 6;
    case THURSDAY  -> 8;
    case WEDNESDAY -> 9;
};
// compile error: 'switch' expression does not cover all possible input values
```

So we should cover all possible cases. Use `default` if we are not sure what all cases can come:

```java
int count = switch (day) {
    case MONDAY    -> 6;
    case THURSDAY  -> 8;
    case WEDNESDAY -> 9;
    default        -> 0;
};
```

or

```java
int count = switch (day) {
    case MONDAY    -> 6;
    case THURSDAY  -> 8;
    case WEDNESDAY -> 9;
    default        -> throw new IllegalArgumentException("not allowed");
};
```

(With an `enum`, if every constant is listed the `default` is not needed.)

## 6. 5th problem: all case blocks share the same scope

**Old switch statement:** a variable declared in one case is visible in the others, so the same name cannot be declared twice.

```java
switch (day) {
    case MONDAY:
        String stringVal = "Monday";
        System.out.println(stringVal);
        break;

    case TUESDAY: {
        String stringVal = "Tuesday";     // error: Variable 'stringVal' is already defined in the scope
        System.out.println(stringVal);
        break;
    }
}
```

To resolve this in the old style, we have to specifically make sure we used **blocks** around each case:

```java
switch (day) {
    case MONDAY: {
        String stringVal = "Monday";
        System.out.println(stringVal);
        break;
    }

    case TUESDAY: {
        String stringVal = "Tuesday";
        System.out.println(stringVal);
        break;
    }
}
```

**Java 14 switch:** each `case` with `->` is **treated as an independent scope.**

```java
String msg = switch (day) {
    case MONDAY -> {
        String stringVal = "Monday";
        yield stringVal;
    }
    case TUESDAY -> {
        String stringVal = "Tuesday";
        yield stringVal;
    }
    default -> "others";
};
```

## 7. Old style `case L:` with the new feature

`yield` also works with the old colon style:

```java
int day = 1;

String typeOfDay = switch (day) {
    case 1, 7:
        yield "Weekend";        // new feature: yield
    case 2, 3, 4, 5, 6:
        yield "Weekday";
    default:
        yield "Invalid";
};
```

- Before Java 14, **colon cases could not return values.** Now they can, via `yield`.
- We still need `break` if it is just a **statement switch** (not returning), else it will fall through.

## 8. Runnable demo (Java 14 or later)

```java
public class SwitchDemo {
    enum Days { MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY }

    public static void main(String[] args) {
        Days day = Days.FRIDAY;

        // 1 + 2: comma grouping and arrow labels, no break needed
        switch (day) {
            case MONDAY, FRIDAY, SUNDAY -> System.out.println(6);
            case TUESDAY -> System.out.println(7);
            case THURSDAY, SATURDAY -> System.out.println(8);
            case WEDNESDAY -> System.out.println(9);
        }

        // 3: switch as an expression
        int count = switch (day) {
            case MONDAY, FRIDAY, SUNDAY -> 6;
            case TUESDAY -> 7;
            case THURSDAY, SATURDAY -> 8;
            case WEDNESDAY -> 9;
        };
        System.out.println(count);

        // 3: block + yield
        int count2 = switch (day) {
            case MONDAY, FRIDAY, SUNDAY -> {
                if (day == Days.SUNDAY) {
                    throw new IllegalArgumentException("Sunday is holiday");
                }
                yield 6;
            }
            case TUESDAY -> 7;
            case THURSDAY, SATURDAY -> 8;
            case WEDNESDAY -> 9;
        };
        System.out.println(count2);

        // 4: not all cases covered, so default is needed
        int partial = switch (day) {
            case MONDAY -> 6;
            case THURSDAY -> 8;
            case WEDNESDAY -> 9;
            default -> 0;
        };
        System.out.println(partial);

        // 5: each arrow case has its own scope
        String msg = switch (day) {
            case MONDAY -> {
                String stringVal = "Monday";
                yield stringVal;
            }
            case TUESDAY -> {
                String stringVal = "Tuesday";
                yield stringVal;
            }
            default -> "others";
        };
        System.out.println(msg);

        // old style case L: with yield
        int d = 1;
        String typeOfDay = switch (d) {
            case 1, 7:
                yield "Weekend";
            case 2, 3, 4, 5, 6:
                yield "Weekday";
            default:
                yield "Invalid";
        };
        System.out.println(typeOfDay);

        // old style fall through
        switch (Days.MONDAY) {
            case MONDAY:
            case FRIDAY:
            case SUNDAY:
                System.out.println(6);
            case TUESDAY:
                System.out.println(7);
                break;
            default:
                break;
        }
    }
}
```

Output:

```
6
6
6
0
others
Weekend
6
7
```

(The last two lines are the old style fall through: `MONDAY` has no code, falls to `FRIDAY`, `SUNDAY`, runs `6`, then falls into `TUESDAY` and runs `7`.)

| Problem in the old switch | Java 14 fix |
|---|---|
| each case needs its own line | `case A, B, C` |
| fall through if `break` is missed | `case L ->` runs only the right side |
| cannot return a value | switch is an expression, `yield` inside a block |
| compiler does not check all values are covered | an expression switch must be exhaustive (all cases or `default`) |
| all cases share one scope | each `->` case has its own scope |

**In simple words:** the new switch is shorter (`->`, commas), safer (no accidental fall through, compiler checks you handled every value) and can hand back a result like a normal expression.

---

<!-- nav -->
⬅ [41 Java 17: Sealed Classes and Interfaces](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [43 Java 16: Pattern Matching for instanceof](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/43_Pattern_Matching_instanceof_Notes.md) ➡
<!-- nav -->
