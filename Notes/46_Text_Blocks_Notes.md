# Java 15: Text Blocks (Java #46)

<!-- nav -->
⬅ [45 Java 16: Records](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/45_Records_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [47 Optionals (Java 8–11)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/47_Optionals_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1DkRnpbBtgQQiFCuhWtjteWFWcEBGYS-9/view?usp=drive_link

## 1. The problem

Two common use cases for multiline strings in Java code are SQL queries and JSON.

```java
String query = "SELECT e.id, e.name\n"
             + "FROM employees e\n"
             + "WHERE e.salary > 6000\n"
             + "ORDER BY e.name ASC;";
```

```java
String jsonString = "{\n" +
        "    \"name\": \"Shrayansh Jain\",\n" +
        "    \"country\": \"India\",\n" +
        "    \"profession\": \"Software Engineer\"\n" +
        "}";
```

**Disadvantages of such multi-line strings:**

- **Difficult to read** due to too many special characters:
  - `\n` : newline character
  - `\\` : escape character
  - `+` : string concatenation
- **Error prone.** If the `,` is removed from the JSON string below by mistake, it is very difficult to identify:

```java
String jsonString = "{\n" +
        "    \"name\": \"Shrayansh Jain\"\n" +      // comma missing here
        "    \"country\": \"India\",\n" +
        "    \"profession\": \"Software Engineer\"\n" +
        "}";
```

- **Hard to maintain**, as a small change requires editing multiple lines carefully.
- **Not good for copy paste**, as we cannot directly copy the SQL from our IDE to a DB tool or a JSON validator without cleanup.

## 2. Solution: Text Block

- It is **finalized in Java 15.**
- It is a **multi-line string literal** used to make writing and reading multi-line text easier.
- It **starts and ends with three double quotes (`"""`).**

```java
String text = """
        This is a multiline text block.
        Which is easy to read and write.
        """;
```

Now the same 2 examples with a text block:

```java
String query = """
    SELECT e.id, e.name
    FROM employees e
    WHERE e.salary > 6000
    ORDER BY e.name ASC;
    """;

String jsonString = """
    {
        "name": "SJ",
        "country": "India",
        "profession": "SDE"
    }
    """;
```

**Internally, a text block (`"""`) is compiled into a regular String object only.** The .class file for

```java
public String learnTextBlock() {
    String jsonString = """
            {
                "name": "Shrayansh Jain",
                "country": "India",
                "profession": "Software Engineer"
            }
            """;
    return jsonString;
}
```

looks like this:

```java
public String learnTextBlock() {
    String var1 = "{\n    \"name\": \"Shrayansh Jain\",\n    \"country\": \"India\",\n    \"profession\": \"Software Engineer\"\n}\n";
    return var1;
}
```

## 3. Rules the compiler follows

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/46_Text_Blocks_Notes-01.png)

### 1. Opening delimiter

After the opening delimiter (`"""`), **text or content is not allowed on the same line.**

Right way:

```java
String jsonString = """
        {
            "name": "Shrayansh Jain",
            "country": "India",
            "profession": "Software Engineer"
        }
        """;
```

Wrong way: content or text just after the opening `"""` delimiter.

```java
String jsonString = """ {
        "name": "Shrayansh Jain",
        ...
    """;
// error: Illegal text block start: missing new line after opening quotes
```

**Why so?** Because the compiler tries to **remove the indentation** (the number of spaces before the text). This rule makes the compiler's job easy, it can clearly determine how many white spaces need to be removed.

Example, without the rule:

```java
String msg = """Hello
    World
    """;
```

The compiler is confused: how many front spaces does it need to remove, 0 (the first line) or 4 (the second line)?

With the rule:

```java
String msg = """
    Hello
    World
    """;
```

The compiler can easily determine the number of white spaces it needs to remove before the text.

### 2. Indentation (leading whitespaces)

**All white spaces before the leftmost text or content are removed.** Any white space after this leftmost content is preserved.

The leftmost content can also be the **closing delimiter**. If the closing `"""` sits further left than the text, the text keeps the extra spaces:

```java
String indented = """
        Hello
          World
    """;
// the closing """ has 4 spaces, so 4 spaces are removed from each line:
// "    Hello\n      World\n"
```

### 3. Trailing whitespace

By default **all trailing white spaces are removed**, but if we want to keep one we have to add `\s` at the end.

Without `\s`:

```java
String jsonString = """
        {
            "name": "Shrayansh Jain",
            "country": "India",
            ...
        }
        """;
// compiled: the spaces after "Shrayansh Jain", are gone
```

With `\s`:

```java
"name": "Shrayansh Jain",          \s
// compiled: the trailing space is preserved: "...Shrayansh Jain\",          \n"
```

### 4. Continuation character

- By default in a text block, for each new line, a **newline char (`\n`) is added** in the compiled string.
- If we want a continuation, we need to use the **continuation char (`\`) at the end of a line.**

Without the continuation character:

```java
public String learnTextBlock() {
    String text = """
            This is a single line
            even though it looks
            like multiple lines.
            """;
    return text;
}
// compiled: "This is a single line\neven though it looks\nlike multiple lines.\n"
```

With the continuation character:

```java
String text = """
        This is a single line \
        even though it looks \
        like multiple lines.
        """;
// compiled: "This is a single line even though it looks like multiple lines.\n"
```

## 4. Methods we can apply on text blocks

As mentioned, it is compiled to a normal String only, so **all methods applicable on String are also applicable on text blocks.**

```java
String json = """
        {
            "name": "Shrayansh",
            "country": "India"
        }
        """.toUpperCase();
// {
//     "NAME": "SHRAYANSH",
//     "COUNTRY": "INDIA"
// }
```

`formatted(...)` fills the `%s` placeholders:

```java
String json = """
        {
            "name": "%s",
            "country": "%s"
        }
        """.formatted("Shrayansh", "India");
// {
//     "name": "Shrayansh",
//     "country": "India"
// }
```

Other methods like `toLowerCase()`, `getBytes(...)`, `toString()` etc. are available as well.

## 5. Runnable demo (Java 15 or later)

```java
public class TextBlockDemo {
    public static void main(String[] args) {

        String query = """
            SELECT e.id, e.name
            FROM employees e
            WHERE e.salary > 6000
            ORDER BY e.name ASC;
            """;
        System.out.print(query);

        String old = "SELECT e.id, e.name\n" + "FROM employees e\n" + "WHERE e.salary > 6000\n" + "ORDER BY e.name ASC;\n";
        System.out.println(query.equals(old));                      // true

        // closing delimiter further left keeps indentation of the text
        String indented = """
                Hello
                  World
            """;
        System.out.println(indented.replace(" ", "."));            // ....Hello  / ......World

        // trailing spaces are removed, \s keeps one
        String trailing = """
            abc   
            def\s
            """;
        System.out.println(trailing.replace(" ", ".").replace("\n", "$"));   // abc$def.$

        // continuation character
        String text = """
            This is a single line \
            even though it looks \
            like multiple lines.
            """;
        System.out.print(text);

        String json = """
            {
                "name": "Shrayansh",
                "country": "India"
            }
            """.toUpperCase();
        System.out.print(json);

        String formatted = """
            {
                "name": "%s",
                "country": "%s"
            }
            """.formatted("Shrayansh", "India");
        System.out.print(formatted);
    }
}
```

**In simple words:** a text block lets you paste SQL or JSON straight into your code between `"""` and `"""` without `\n`, `+` and `\"`. The compiler trims the common left indentation and trailing spaces, puts `\n` at the line ends, and gives you a normal `String`.

---

<!-- nav -->
⬅ [45 Java 16: Records](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/45_Records_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [47 Optionals (Java 8–11)](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/47_Optionals_Notes.md) ➡
<!-- nav -->
