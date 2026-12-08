# Java Collections Framework – Part 1, 2 and 3 (Java #22, #23, #24)

<!-- nav -->
⬅ [21 Control Flow Statements in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [25–26–27 HashMap, LinkedHashMap, TreeMap and Set](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/25_26_27_HashMap_LinkedHashMap_Set_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1gMXDCjmbNrPC_igkTFBoOSfZzUOvCuXy/view?usp=drive_link

Part 1: Framework, Iterable, Collection, Queue, PriorityQueue. Part 2: Comparator vs Comparable. Part 3: Deque and List. (HashMap, LinkedHashMap and Set are in the next collections note.)

# Part 1 – The framework

## 1. What is the Java Collections Framework (JCF)?

- Added in **Java version 1.2**.
- A collection is nothing but **a group of objects**.
- Present in the **`java.util`** package.
- The framework provides us the architecture to manage this "group of objects", i.e. **add, update, delete, search** etc.

## 2. Why do we need it?

- Prior to JCF, we had Array, Vector, Hashtable.
- But the problem with that is there is **no common interface**, so it is difficult to remember the methods for each.

```java
int arr[] = new int[4];
arr[0] = 1;                 // insert an element in an array
int val = arr[0];           // get front element

Vector<Integer> vector = new Vector();
vector.add(1);              // insert an element in a vector
vector.get(0);              // get element
```

Different class, different method names for the same job. With JCF every collection speaks the same set of methods.

## 3. Hierarchy

Blue boxes are interfaces, purple boxes are concrete classes.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/22_23_24_Collections_Framework_Notes-01.png)

The Map family:

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/22_23_24_Collections_Framework_Notes-02.png)

- `Iterable` → `Collection` → `Queue`, `List`, `Set`.
- `Queue` → `Deque`. `PriorityQueue` implements `Queue`. `ArrayDeque` and `LinkedList` implement `Deque`.
- `List` is implemented by `ArrayList`, `Vector`, `LinkedList`. `Stack` extends `Vector`.
- `Set` → `SortedSet` → `NavigableSet` → `TreeSet`. `HashSet` and `LinkedHashSet` implement `Set`.
- `Map` is a separate tree: `SortedMap` → `TreeMap`; `HashMap`, `HashTable`, `LinkedHashMap`.

## 4. Iterable – used to TRAVERSE the collection

| # | Method | Available in | Usage |
|---|---|---|---|
| 1 | `iterator()` | Java 1.5 | Returns an `Iterator` object, which provides the methods below to iterate the collection. |
| 2 | `forEach()` | Java 1.8 | Iterate the collection using a lambda expression. The lambda is called for each element in the collection. |

Methods of the `Iterator`:

| Method | Usage |
|---|---|
| `hasNext()` | Returns true if there are more elements in the collection |
| `next()` | Returns the next element in the iteration |
| `remove()` | Removes the last element returned by the iterator |

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>();
        values.add(1);
        values.add(2);
        values.add(3);
        values.add(4);

        // using iterator
        System.out.println("Iterating the values using iterator method");
        Iterator<Integer> valuesIterator = values.iterator();
        while (valuesIterator.hasNext()) {
            int val = valuesIterator.next();
            System.out.println(val);
            if (val == 3) {
                valuesIterator.remove();       // safe way to remove while iterating
            }
        }

        System.out.println("Iterating the values using for-each loop");
        for (int val : values) {
            System.out.println(val);           // 1 2 4  (3 was removed)
        }

        // using forEach method
        System.out.println("testing forEach method");
        values.forEach((Integer val) -> System.out.println(val));   // 1 2 4
    }
}
```

## 5. Collection – represents a group of objects

It is an interface which provides methods to work on a group of objects. These are the most commonly used methods, implemented by its child classes like `ArrayList`, `Stack`, `LinkedList` etc.

| # | Method | Since | Usage |
|---|---|---|---|
| 1 | `size()` | 1.2 | Returns the total number of elements present in the collection |
| 2 | `isEmpty()` | 1.2 | Checks whether the collection is empty. Returns true/false |
| 3 | `contains()` | 1.2 | Searches an element in the collection, returns true/false |
| 4 | `toArray()` | 1.2 | Converts the collection into an array |
| 5 | `add()` | 1.2 | Inserts an element in the collection |
| 6 | `remove()` | 1.2 | Removes an element from the collection |
| 7 | `addAll()` | 1.2 | Inserts one collection into another collection |
| 8 | `removeAll()` | 1.2 | Removes all the elements from the collection which are present in the collection passed in the parameter |
| 9 | `clear()` | 1.2 | Removes all the elements from the collection |
| 10 | `equals()` | 1.2 | Checks if 2 collections are equal or not |
| 11 | `stream()` and `parallelStream()` | 1.8 | Effective way to work with a collection: filtering, processing data etc. (important, see the Streams note) |
| 12 | `iterator()` | 1.2 | As the Iterable interface was added in Java 1.5, before this this method was used to iterate the collection, and it can still be used |

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>();
        values.add(2);
        values.add(3);
        values.add(4);

        System.out.println("size: " + values.size());                       // 3
        System.out.println("isEmpty: " + values.isEmpty());                 // false
        System.out.println("contains: " + values.contains(5));              // false

        values.add(5);
        System.out.println("added: " + values.contains(5));                 // true

        values.remove(3);                                                   // remove using INDEX 3 (the element 5)
        System.out.println("removed using index: " + values.contains(5));   // false

        values.remove(Integer.valueOf(3));                                  // remove using OBJECT (first occurrence of value 3)
        System.out.println("removed using object: " + values.contains(3));  // false

        Stack<Integer> stackValues = new Stack<>();
        stackValues.add(6);
        stackValues.add(7);
        stackValues.add(8);

        values.addAll(stackValues);
        System.out.println("addAll test using containsAll: " + values.containsAll(stackValues));   // true

        values.remove(Integer.valueOf(7));
        System.out.println("containsAll after removing 1 element: " + values.containsAll(stackValues));  // false

        values.removeAll(stackValues);
        System.out.println("removeAll: " + values.contains(8));             // false

        values.clear();
        System.out.println("clear: " + values.isEmpty());                   // true
    }
}
```

(`remove(int index)` vs `remove(Object o)` is a common trap in a `List<Integer>`: `remove(3)` removes the element at index 3, `remove(Integer.valueOf(3))` removes the value 3.)

## 6. Collection vs Collections

- **`Collection`** is part of the Java Collection Framework. It is an **interface** which exposes various methods that are implemented by various collection classes like `ArrayList`, `Stack`, `LinkedList` etc.
- **`Collections`** is a **utility class** and provides **static methods** which are used to operate on collections, like sorting, swapping, searching, reverse, copy etc.

Methods of `Collections`: `sort`, `binarySearch`, `get`, `reverse`, `shuffle`, `swap`, `copy`, `min`, `max`, `rotate`, `unmodifiableCollection` and more.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> values = new ArrayList<>();
        values.add(1);
        values.add(3);
        values.add(2);
        values.add(4);

        System.out.println("max value:" + Collections.max(values));    // 4
        System.out.println("min value:" + Collections.min(values));    // 1
        Collections.sort(values);
        System.out.println("sorted");
        values.forEach((Integer val) -> System.out.println(val));      // 1 2 3 4

        Collections.reverse(values);
        System.out.println(values);                                    // [4, 3, 2, 1]
        Collections.swap(values, 0, 3);
        System.out.println(values);                                    // [1, 3, 2, 4]
    }
}
```

## 7. Queue

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/22_23_24_Collections_Framework_Notes-03.png)

- `Queue` is an **interface**, a child of the `Collection` interface.
- Generally a queue follows the **FIFO** (First In First Out) approach, but there are exceptions like `PriorityQueue`.
- It supports all the methods available in `Collection` plus some other methods mentioned below.
- Insert at the **rear**, remove from the **front**.

| # | Method | Usage |
|---|---|---|
| 1 | `add()` | Inserts the element into the queue. Returns true if the insertion is successful, **throws an exception** if the insertion fails. Inserting `null` is not allowed and throws `NullPointerException` (NPE). |
| 2 | `offer()` | Inserts the element into the queue. Returns true if the insertion is successful and **false** if the insertion fails. `null` is not allowed (NPE). |
| 3 | `poll()` | Retrieves and removes the head of the queue. Returns **null** if the queue is empty. |
| 4 | `remove()` | Retrieves and removes the head of the queue. Throws `NoSuchElementException` if the queue is empty. |
| 5 | `peek()` | Retrieves the value present at the head of the queue but does not remove it. Returns **null** if the queue is empty. |
| 6 | `element()` | Retrieves the value present at the head of the queue but does not remove it. Throws `NoSuchElementException` if the queue is empty. |

```java
import java.util.*;

public class QueueDemo {
    public static void main(String[] args) {
        Queue<Integer> q = new LinkedList<>();
        q.add(10);
        q.offer(20);
        q.offer(30);

        System.out.println(q.peek());      // 10  (head, not removed)
        System.out.println(q.poll());      // 10  (head, removed)
        System.out.println(q.remove());    // 20
        System.out.println(q.element());   // 30
        q.poll();                          // 30
        System.out.println(q.poll());      // null   (poll on empty queue)
        System.out.println(q.peek());      // null
        // q.remove();                     // NoSuchElementException
        // q.element();                    // NoSuchElementException
    }
}
```

**In simple words:** both `add`/`offer` do the same thing, they differ only in how they fail (exception vs false). Same for `remove`/`poll` and `element`/`peek`: the "safe" versions return null or false instead of throwing.

## 8. PriorityQueue

- It is a type of Queue (`PriorityQueue` implements `Queue`).
- It is of 2 types: **Minimum Priority Queue** and **Maximum Priority Queue**.
- It is based on a **priority heap** (min heap and max heap).
- Elements are ordered according to either **natural ordering (by default)** or by a **Comparator** provided at queue construction time.

**Min priority queue**

```java
import java.util.*;

public class MinPriorityQueueExample {
    public static void main(String args[]) {

        // min priority queue, used to solve problems of min heap.
        PriorityQueue<Integer> minPQ = new PriorityQueue<>();
        minPQ.add(5);
        minPQ.add(2);
        minPQ.add(8);
        minPQ.add(1);

        // lets print all the values
        minPQ.forEach((Integer val) -> System.out.println(val));    // 1 2 8 5  (heap order, not fully sorted)

        // remove top element from the PQ and print
        while (!minPQ.isEmpty()) {
            int val = minPQ.poll();
            System.out.println("remove from top:" + val);           // 1, 2, 5, 8
        }
    }
}
```

**Max priority queue**

```java
import java.util.*;

public class MaxPriorityQueue {
    public static void main(String args[]) {

        // max priority queue, used to solve problems of max heap
        PriorityQueue<Integer> maxPQ = new PriorityQueue<>((Integer a, Integer b) -> b - a);
        maxPQ.add(5);
        maxPQ.add(2);
        maxPQ.add(8);
        maxPQ.add(1);

        // lets print all the values
        maxPQ.forEach((Integer val) -> System.out.println(val));    // 8 2 5 1 (heap order)

        while (!maxPQ.isEmpty()) {
            int val = maxPQ.poll();
            System.out.println("remove from top:" + val);           // 8, 5, 2, 1
        }
    }
}
```

Note: iterating a `PriorityQueue` with `forEach` shows the internal heap order, only `poll()` returns the elements in priority order.

**Time complexity**

| Operation | Complexity |
|---|---|
| `add` and `offer` | O(log n) |
| `peek` | O(1) |
| `poll` and remove head element | O(log n) |
| remove arbitrary element | O(n) |

# Part 2 – Comparator vs Comparable

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/22_23_24_Collections_Framework_Notes-05.png)

Comparator and Comparable **both provide a way to sort a collection of objects.**

## 9. Primitive collection sorting

```java
int[] array = {1, 2, 3, 4};
Arrays.sort(array);               // sorted in ascending order (uses DualPivotQuicksort internally)
```

## 10. Object collection sorting

```java
public class Car {
    String carName;
    String carType;

    Car(String name, String type) {
        this.carName = name;
        this.carType = type;
    }
}

public class Main {
    public static void main(String[] args) {
        Car[] carArray = new Car[3];
        carArray[0] = new Car("SUV", "petrol");
        carArray[1] = new Car("Sedan", "diesel");
        carArray[2] = new Car("HatchBack", "CNG");

        Arrays.sort(carArray);
    }
}
// Exception in thread "main" java.lang.ClassCastException: Car cannot be cast to java.lang.Comparable
```

Java does not know how to compare two `Car` objects. **How to sort the object array?** With the help of **Comparator** or **Comparable**.

| | Comparator | Comparable |
|---|---|---|
| Method | `int compare(T obj1, T obj2)` | `int compareTo(T obj2)` |
| Where | outside the class (separate class or a lambda) | inside the class itself |
| Meaning | The sorting algorithm uses this `compare` method to compare 2 variables and decide whether to swap them or not. | The sorting algorithm uses this `compareTo` method to compare 2 variables and decide whether to swap them or not. |

The method returns:
- a **positive number** (1): if v1 is bigger than v2
- **0**: if v1 and v2 are equal
- a **negative number** (-1): if v1 is smaller than v2

Mostly in the algorithm, if this method returns a positive value, it swaps the values.

## 11. Comparator with a lambda

```java
public class Main {
    public static void main(String[] args) {
        Integer a[] = {6, 4, 1, 9, 2, 11};
        Arrays.sort(a, (Integer val1, Integer val2) -> val1 - val2);     // ascending

        for (int v : a) {
            System.out.println(v);          // 1 2 4 6 9 11
        }
    }
}
```

```java
Arrays.sort(a, (Integer val1, Integer val2) -> val2 - val1);            // descending
// 11 9 6 4 2 1
```

Sort the `Car` array by car type, descending (`obj2` compared to `obj1`):

```java
Arrays.sort(carArray, (Car obj1, Car obj2) -> obj2.carType.compareTo(obj1.carType));
for (Car car : carArray) {
    System.out.println(car.carName + ".." + car.carType);
}
// SUV..petrol
// Sedan..diesel
// HatchBack..cng
```

Sort ascending by car name:

```java
Arrays.sort(carArray, (Car obj1, Car obj2) -> obj1.carName.compareTo(obj2.carName));
// hatchback..cng
// sedan..diesel
// suv..petrol
```

On a `List`, use `Collections.sort(list, comparator)`:

```java
List<Car> cars = new ArrayList<>();
cars.add(new Car("suv", "petrol"));
cars.add(new Car("sedan", "diesel"));
cars.add(new Car("hatchback", "cng"));

Collections.sort(cars, (Car ob1, Car ob2) -> ob2.carName.compareTo(ob1.carName));   // descending by name
cars.forEach((Car carObj) -> System.out.println(carObj.carName + ".." + carObj.carType));
// suv..petrol
// sedan..diesel
// hatchback..cng
```

## 12. Comparator as a separate class

```java
public class CarNameComparator implements Comparator<Car> {

    @Override
    public int compare(Car o1, Car o2) {
        return o2.carName.compareTo(o1.carName);
    }
}

public class Main {
    public static void main(String[] args) {
        List<Car> cars = new ArrayList<>();
        cars.add(new Car("suv", "petrol"));
        cars.add(new Car("sedan", "diesel"));
        cars.add(new Car("hatchback", "cng"));

        Collections.sort(cars, new CarNameComparator());

        cars.forEach((Car carObj) -> System.out.println(carObj.carName + ".." + carObj.carType));
    }
}
// suv..petrol
// sedan..diesel
// hatchback..cng
```

## 13. Comparable, implemented by the class itself

The class decides its own **natural order** by implementing `Comparable<Car>` and its `compareTo` method.

```java
public class Car implements Comparable<Car> {
    String carName;
    String carType;

    Car() { }

    Car(String name, String type) {
        this.carName = name;
        this.carType = type;
    }

    @Override
    public int compareTo(Car o) {
        return this.carName.compareTo(o.carName);       // natural order: by carName ascending
    }
}

public class Main {
    public static void main(String[] args) {
        List<Car> cars = new ArrayList<>();
        cars.add(new Car("suv", "petrol"));
        cars.add(new Car("sedan", "diesel"));
        cars.add(new Car("hatchback", "cng"));

        Collections.sort(cars);        // no comparator needed now

        cars.forEach((Car carObj) -> System.out.println(carObj.carName + ".." + carObj.carType));
    }
}
// hatchback..cng
// sedan..diesel
// suv..petrol
```

**In simple words:** `Comparable` = "I know how to compare myself" (one built-in order). `Comparator` = "someone else tells you how to compare two of them" (as many orders as you like, no change to the class).

# Part 3 – Deque and List

## 14. Deque

**Deque** stands for **Double Ended Queue**: addition and removal can be done from **both the sides** of the queue.

Hierarchy: `Iterable` → `Collection` → `Queue` → `Deque` → `ArrayDeque` (and `PriorityQueue` implements `Queue`).

### Methods available in the Deque interface

Methods of `Collection` + `Queue` (add, offer, poll, remove, peek, element) + the Deque methods below.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/22_23_24_Collections_Framework_Notes-04.png)

| | Throws exception (first end) | Does not throw (first end) | Throws exception (last end) | Does not throw (last end) |
|---|---|---|---|---|
| **Insert** | `addFirst(e)` | `offerFirst(e)` returns true/false | `addLast(e)` | `offerLast(e)` returns true/false |
| **Remove** | `removeFirst()` | `pollFirst()` returns null if the deque is empty | `removeLast()` | `pollLast()` returns null if the deque is empty |
| **Examine** | `getFirst()` | `peekFirst()` returns null if the deque is empty | `getLast()` | `peekLast()` returns null if the deque is empty |

Using these methods, we can even use a Deque to implement both a **STACK (LIFO)** and a **QUEUE (FIFO)**.
- To use it as a stack, `push()` and `pop()` are available: `push()` internally calls `addFirst()`, `pop()` internally calls `removeFirst()`.

### ArrayDeque

`ArrayDeque` (a concrete class) implements the methods available in the `Queue` and `Deque` interfaces.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {

        // as a QUEUE (FIFO)
        ArrayDeque<Integer> arrayDequeAsQueue = new ArrayDeque<>();
        // insertion
        arrayDequeAsQueue.addLast(1);
        arrayDequeAsQueue.addLast(5);
        arrayDequeAsQueue.addLast(10);

        // deletion
        int element = arrayDequeAsQueue.removeFirst();
        System.out.println(element);                  // 1

        // as a STACK, LIFO (last in first out)
        ArrayDeque<Integer> arrayDequeAsStack = new ArrayDeque<>();
        arrayDequeAsStack.addFirst(1);
        arrayDequeAsStack.addFirst(5);
        arrayDequeAsStack.addFirst(10);

        // deletion
        int removedElem = arrayDequeAsStack.removeFirst();
        System.out.println(removedElem);              // 10
    }
}
```

Queue-method mapping inside `ArrayDeque`:

| Queue method | Internally calls |
|---|---|
| `add()` | `addLast()` |
| `offer()` | `offerLast()` |
| `poll()` | `pollFirst()` |
| `remove()` | `removeFirst()` |
| `peek()` | `peekFirst()` |
| `element()` | `getFirst()` |

**Time complexity**
- Insertion: **amortized** (most of the time, on average) O(1), except a few cases: **O(n)** when the queue size threshold is reached and we try to insert an element at the end or front, as the values are copied to a new, bigger array.
- Deletion: O(1)
- Search: O(1) (for the head/tail elements; searching an arbitrary value is O(n))

**Space complexity:** O(n)

| Collection | Thread safe | Maintains insertion order | Null elements allowed | Duplicates allowed | Thread-safe version |
|---|---|---|---|---|---|
| PriorityQueue | No | No | No | Yes | `PriorityBlockingQueue` |
| ArrayDeque | No | Yes | No | Yes | `ConcurrentLinkedDeque` |

```java
PriorityBlockingQueue<Integer> pq = new PriorityBlockingQueue<>();
pq.add(5);
pq.add(2);
System.out.println(pq.peek());                  // 2

ConcurrentLinkedDeque<Integer> ob = new ConcurrentLinkedDeque<>();
ob.addFirst(2);
ob.addLast(1);
System.out.println(ob.removeLast());            // 1
```

## 15. List

A **List** is an **ordered collection of objects** in which **duplicate values can be stored**.

**How does it differ from Queue?**
- A Queue is also a collection of objects, but in a queue insertion / removal / access can only happen **either at the start or the end**. In a List, data can be **inserted, removed or accessed from anywhere**.
- In a List, the user can decide where to insert or access using the **index (starting from 0)**.

Hierarchy: `Iterable` → `Collection` → `List` → implemented by `ArrayList`, `Vector`, `LinkedList`; `Stack` extends `Vector`.

### Methods available in the List interface

Methods of the `Collection` interface (see the table above) **plus the new methods defined in `List`**:

| # | Method | Usage |
|---|---|---|
| 1 | `add(int index, E element)` | Inserts the element at the specific position in the list. If there is any element at that position, it shifts it to the right. |
| 2 | `addAll(int index, Collection c)` | Inserts all the elements of the specified collection into this list at the specific index, and shifts the element at this index and the subsequent elements to the right. |
| 3 | `replaceAll(UnaryOperator op)` | Replaces each element of the list with the result of applying the operator to the element. |
| 4 | `sort(Comparator c)` | Sorts based on the order provided by the comparator. |
| 5 | `get(int index)` | Returns the element at the specified position in the list. |
| 6 | `set(int index, E element)` | Replaces the element at the specified index in the list with the element provided. |
| 7 | `remove(int index)` | Removes the element from the index and shifts the subsequent elements to the left. |
| 8 | `indexOf(Object o)` | Returns the index of the first occurrence of the specified element in the list. -1 if the list does not contain the element. |
| 9 | `lastIndexOf(Object o)` | Returns the index of the last occurrence of the specified element. -1 if not present. |
| 10 | `ListIterator<E> listIterator()` | Returns a `ListIterator` (see below). |
| 11 | `ListIterator<E> listIterator(int index)` | Starts the iterator from the specific index. The index indicates the first element that would be returned by an initial call to `next()`. |
| 12 | `List<E> subList(int fromIndex, int toIndex)` | Returns the portion of the list. `fromIndex` is inclusive, `toIndex` is exclusive. If `fromIndex == toIndex`, the sublist is empty. **Any change in the sublist will change the main list also and vice versa.** |

**ListIterator** extends `Iterator`. It has all the `Iterator` methods (`hasNext()`, `next()`, `remove()`) and helps to iterate in the **forward** direction, **plus** these new methods to iterate in the **backward** direction:

| Method | Usage |
|---|---|
| `boolean hasPrevious()` | Returns true if there are more elements in the list while traversing in reverse order |
| `E previous()` | Returns the previous element and moves the cursor position backward |
| `int nextIndex()` | Returns the index of the next element (the size of the list if it is at the end) |
| `int previousIndex()` | Returns the index of the previous element (-1 if it is at the beginning) |
| `set(E e)` | Replaces the last element returned by `next` or `previous` with the specified element |
| `add(E e)` | Inserts the specified element immediately before the element that would be returned by `next` and after the element that would be returned by `previous`. A subsequent call to `next()` is unaffected. |

```java
import java.util.*;

public class ListDemo {
    public static void main(String[] args) {
        List<Integer> list1 = new ArrayList<>();

        // add(int index, Element e)
        list1.add(0, 100);
        list1.add(1, 200);
        list1.add(2, 300);

        // addAll(int index, Collection c)
        List<Integer> list2 = new ArrayList<>();
        list2.add(0, 400);
        list2.add(1, 500);
        list2.add(2, 600);
        list1.addAll(2, list2);
        list1.forEach(val -> System.out.print(val + " "));        // 100 200 400 500 600 300
        System.out.println();

        // replaceAll(UnaryOperator op)
        list1.replaceAll(val -> -1 * val);
        System.out.println("after replace all: " + list1);        // [-100, -200, -400, -500, -600, -300]

        // sort(Comparator c)
        list1.sort((val1, val2) -> val1 - val2);
        System.out.println("after sorting in increasing order: " + list1);   // [-600, -500, -400, -300, -200, -100]

        // get(int index)
        System.out.println("value present at index 2 is: " + list1.get(2));   // -400

        // set(int index, Element e)
        list1.set(1, -4000);
        System.out.println("after set method: " + list1);

        // remove(int index)
        list1.remove(2);
        System.out.println("after removing: " + list1);

        // indexOf(Object o)
        System.out.println("index of -200: " + list1.indexOf(-200));

        // traversing backward with ListIterator (start from the end)
        ListIterator<Integer> listIterator1 = list1.listIterator(list1.size());
        while (listIterator1.hasPrevious()) {
            int previousVal = listIterator1.previous();
            System.out.println("traversing backward: " + previousVal
                    + " nextIndex: " + listIterator1.nextIndex()
                    + " previous index: " + listIterator1.previousIndex());
            if (previousVal == -200) {
                listIterator1.set(-50);            // replace while traversing
            }
        }

        // traversing forward
        ListIterator<Integer> listIterator2 = list1.listIterator();
        while (listIterator2.hasNext()) {
            int val = listIterator2.next();
            if (val == -50) {
                listIterator2.add(-100);           // insert right after the current element
            }
        }
        System.out.println("after add: " + list1);

        // subList(from, to): a VIEW of the main list
        List<Integer> subList = list1.subList(1, 3);
        System.out.println("sublist: " + subList);
        subList.add(-900);                          // changes the main list also
        System.out.println("after value added in sublist: " + list1);
    }
}
```

### ArrayList

- The data structure used is a **dynamic array**.
- Elements are accessed via **index**.

**Time complexity**
- Insertion:
  - **O(1)** when inserting the element at the end of the array and space is sufficient.
  - **O(n)** when inserting the element at a particular index of the array, as it requires shifting of the values.
  - **O(n)** when the array size threshold is reached and we try to insert an element at the end, as the values are copied to a new, bigger array.
- Deletion: **O(n)**, we have to shift all the values.
- Search (by index): **O(1)**.

**Space complexity:** O(n)

| Collection | Thread safe | Maintains insertion order | Null allowed | Duplicates allowed | Thread-safe version |
|---|---|---|---|---|---|
| ArrayList | No | Yes | Yes | Yes | `CopyOnWriteArrayList` |

```java
List<Integer> list = new CopyOnWriteArrayList<>();
list.add(0, 100);
System.out.println(list.get(0));       // 100
```

### LinkedList

- The data structure used is a **linked list** (each node points to the next).
- `LinkedList` implements **both `Deque` and `List`**.
- So it supports Deque methods like `getFirst`, `getLast`, `removeFirst`, `removeLast` etc. **plus** index based operations like List: `get(index)`, `add(index, object)` etc.

```java
import java.util.*;

public class LinkedListExample {
    public static void main(String args[]) {
        LinkedList<Integer> list = new LinkedList<>();

        // using deque functionality
        list.addLast(200);
        list.addLast(300);
        list.addLast(400);
        list.addFirst(100);
        System.out.println(list.getFirst());                          // 100

        // using list functionality
        LinkedList<Integer> list2 = new LinkedList<>();
        list2.add(0, 100);
        list2.add(1, 300);
        list2.add(2, 400);
        list2.add(1, 200);
        System.out.println(list2.get(1) + " and " + list2.get(2));    // 200 and 300
    }
}
```

**Time complexity**
- Insertion at start and end: **O(1)**
- Insertion at a particular index: **O(n)** for the lookup of the index + O(1) for adding
- Search: **O(n)**
- Deletion at start or end: **O(1)**
- Deletion at a specific index: **O(n)** for the lookup of the index + O(1) for removal

**Space complexity:** O(n)

| Collection | Thread safe | Maintains insertion order | Null allowed | Duplicates allowed | Thread-safe version |
|---|---|---|---|---|---|
| LinkedList | No | Yes | Yes | Yes | `ConcurrentLinkedQueue` / `CopyOnWriteArrayList` |

### Vector

- Exactly the same as `ArrayList`, elements can be accessed via index.
- But it is **thread safe**.
- It puts a **lock** when an operation is performed on the vector.
- **Less efficient** than `ArrayList`, as for each operation it does lock / unlock internally.

```java
public class VectorExample {
    public static void main(String args[]) {
        Vector<Integer> obj = new Vector<>();
        obj.add(0, 200);
        System.out.println(obj.get(0));       // 200
    }
}
```

| Collection | Thread safe | Maintains insertion order | Null allowed | Duplicates allowed | Thread-safe version |
|---|---|---|---|---|---|
| Vector | Yes | Yes | Yes | Yes | N/A |

### Stack

- Represents **LIFO** (Last In First Out) operations.
- Since it extends `Vector`, its methods are also **synchronized**.
- **How is it different from Deque:** a Deque is not thread safe, a Stack is.

```java
public class StackExample {
    public static void main(String args[]) {
        Stack<Integer> stack = new Stack<>();
        stack.push(1);
        stack.push(2);
        System.out.println(stack.pop());      // 2   (last in, first out)
    }
}
```

**Time complexity:** Insertion O(1), deletion O(1), search O(n). **Space complexity:** O(n).

| Collection | Thread safe | Maintains insertion order | Null allowed | Duplicates allowed | Thread-safe version |
|---|---|---|---|---|---|
| Stack | Yes | No | Yes | Yes | N/A |

(In modern code `ArrayDeque` is usually preferred over `Stack` when thread safety is not needed.)

## 16. Quick comparison of the list-like classes

| Class | Data structure | Index access | Insert / delete in the middle | Thread safe |
|---|---|---|---|---|
| ArrayList | dynamic array | O(1) | O(n) shifting | No |
| LinkedList | doubly linked list | O(n) | O(1) once the node is found | No |
| Vector | dynamic array | O(1) | O(n) | Yes (locks) |
| Stack | extends Vector | O(1) | | Yes |
| ArrayDeque | resizable array | by ends only | by ends only | No |
| PriorityQueue | heap | peek O(1) | poll O(log n) | No |

**In simple words:** a **List** is an ordered list you can reach by position. A **Queue** is a line where you add at the back and take from the front. A **Deque** is a line you can use from both ends, which also lets it act as a stack. **ArrayList** is the usual default, **LinkedList** is good when you mostly work at the two ends, **PriorityQueue** always hands out the smallest (or largest) element first.

---

<!-- nav -->
⬅ [21 Control Flow Statements in Java](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/21_Control_Flow_Statements_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [25–26–27 HashMap, LinkedHashMap, TreeMap and Set](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/25_26_27_HashMap_LinkedHashMap_Set_Notes.md) ➡
<!-- nav -->
