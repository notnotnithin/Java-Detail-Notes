# Java 21: SequencedCollection, SequencedSet and SequencedMap (Java #40)

<!-- nav -->
⬅ [39 Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [41 Java 17: Sealed Classes and Interfaces](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1SpDB_VClW_XGCIDH_BfZmKwYkXUDL7yI/view?usp=drive_link

These are **new interfaces added in the existing Java Collection hierarchy** (Java 21).

Before understanding them, let us first see the existing Collection hierarchy and where these new interfaces fit into it. Each type of collection is covered in depth in [22–24 Collections Framework](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md) and [25–27 HashMap, LinkedHashMap, Set](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/25_26_27_HashMap_LinkedHashMap_Set_Notes.md).

## 1. New hierarchy (Java 21+)

The highlighted boxes are the **new interfaces**, all the others already existed.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/40_Sequenced_Collection_Notes-01.png)

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/40_Sequenced_Collection_Notes-02.png)

- `SequencedCollection` extends `Collection`. `List` and `Deque` now extend it.
- `SequencedSet` extends both `SequencedCollection` and `Set`. `SortedSet` (so `NavigableSet` and `TreeSet`) and `LinkedHashSet` are sequenced sets.
- `SequencedMap` extends `Map`. `SortedMap` (so `NavigableMap` and `TreeMap`) and `LinkedHashMap` are sequenced maps.
- `Queue`, `PriorityQueue`, `HashSet`, `HashMap` and `HashTable` are **not** part of the new interfaces.

Three questions come to mind:

1. What is the criteria of putting these interfaces at this specific place? Why are `Queue` and `PriorityQueue` left out?
2. Why exactly are these interfaces required? What is the gap they are trying to fill?
3. Why is `SequencedSet` needed, why is `SequencedCollection` not sufficient for that group?

## 2. Question 1: the criteria

Any collection which follows the conditions below can be termed as **Sequenced**:

1. **Predictable iteration.** Elements are returned in a consistent and well defined order every time we iterate. So if a collection maintains elements in **insertion order** or **sorted order** (ascending or descending), it follows predictable iteration.
2. The collection provides support to **access or manipulate the first and last element.**
3. The collection supports a **reversible view.**

### Before Java 21: how each collection did it

| Collection | Predictable iteration | First & last operations | Reversible view | Part of |
|---|---|---|---|---|
| **List** | Insertion order | access: `list.get(0)`, `list.get(list.size() - 1)`; add: `list.add(0, e)`, `list.add(e)`; remove: `list.remove(0)`, `list.remove(list.size() - 1)` | `Collections.reverse(list)` | SequencedCollection |
| **Deque** | Insertion order | `getFirst()`, `getLast()`, `addFirst(e)`, `addLast(e)`, `removeFirst()`, `removeLast()` | `deque.reversed()` | SequencedCollection |
| **Queue** | Insertion order | FIFO (insert at the back, remove from the front): `peek()` = head, `add(e)` = tail, `poll()` = removes head. No access to the last element, no add at first, no remove last. | Not supported directly | N/A |
| **PriorityQueue** | Neither insertion nor sorted order. It uses a heap, which only guarantees that the head is the minimum or maximum (depending on the comparator). The iteration order is not properly sorted or consistent. | `peek()` = top priority value, `poll()` = removes top priority. Adding at first or last happens based on priority, so there is no add at first/last, no access/remove of last. | Not supported | N/A |
| **HashSet** | Neither insertion nor sorted order | Since order is not supported, first or last element access is not supported too | Not supported | N/A |
| **LinkedHashSet** | Insertion order | Needs **manual iteration**: first = `set.iterator().next()`, last = iterate to the end; remove = `it.next(); it.remove();`. It uses a doubly linked list internally, so adding at first would be possible, but the method is not present. `add("A")` adds to the end. | A reverse view is possible (doubly linked list) but **no method was exposed before Java 21** | **SequencedSet** |
| **SortedSet** | Sorted order | `first()`, `last()`; add goes to the first place if smallest, last if largest; remove: `remove(set.first())`, `remove(set.last())` | In `NavigableSet`: `descendingIterator()` / `descendingSet()` | SequencedSet |
| **HashMap**, **HashTable** | Not followed | Not supported | Not supported | N/A |
| **LinkedHashMap** | Insertion order | access: `map.entrySet().iterator().next()` (last needs manual iteration); `map.put(k, v)` adds at the end; remove with `map.entrySet().iterator()` + `remove()`. No putFirst. | Possible internally (doubly linked list) but the method is not present | **SequencedMap** |
| **SortedMap** | Sorted order | `firstKey()`, `lastKey()`, `put(k, v)`, and via `NavigableMap`: `pollFirstEntry()`, `pollLastEntry()` | In `NavigableMap`: `descendingMap()` | SequencedMap |

**Answer to question 1:** `Queue` and `PriorityQueue` do not offer all three properties (no access to both ends, no reverse view, and `PriorityQueue` has no stable iteration order), so they are left out.

**Answer to question 3:** `LinkedHashSet` is placed inside `SequencedSet` and not directly under `SequencedCollection` because `SequencedSet` adds an additional contract, i.e. **NO DUPLICATES.** A set must not have duplicates, a list can.

## 3. Question 2: the gap these interfaces fill

If we observe the collections which are sequenced, we find the same 7 needs:

- Get first
- Get last
- Add first
- Add last
- Remove first
- Remove last
- Reverse view of the collection

There was **no common interface**, each collection had its own method names, which is difficult to remember and maintain (`list.get(0)`, `deque.getFirst()`, `sortedSet.first()`, `linkedHashSet.iterator().next()` all mean "the first element"). That is one of the gaps which `SequencedCollection`, `SequencedSet` and `SequencedMap` are trying to fill.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/40_Sequenced_Collection_Notes-03.png)

```java
public interface SequencedCollection<E> extends Collection<E> {
    void addFirst(E e);
    void addLast(E e);
    E getFirst();
    E getLast();
    E removeFirst();
    E removeLast();
    SequencedCollection<E> reversed();
}

public interface SequencedSet<E> extends SequencedCollection<E>, Set<E> {
    SequencedSet<E> reversed();
}

public interface SequencedMap<K, V> extends Map<K, V> {
    Map.Entry<K, V> firstEntry();
    Map.Entry<K, V> lastEntry();
    Map.Entry<K, V> pollFirstEntry();
    Map.Entry<K, V> pollLastEntry();
    V putFirst(K k, V v);
    V putLast(K k, V v);
    SequencedSet<K> sequencedKeySet();
    SequencedCollection<V> sequencedValues();
    SequencedSet<Map.Entry<K, V>> sequencedEntrySet();
    SequencedMap<K, V> reversed();
}
```

## 4. The same operations using Java 21

| Collection | Declaration | Operations and result |
|---|---|---|
| List | `List<String> list = new ArrayList<>(List.of("B","C","D"));` | `getFirst()` B, `getLast()` D, `addFirst("A")` A,B,C,D, `addLast("Z")` A,B,C,D,Z, `removeFirst()` B,C,D,Z, `removeLast()` B,C,D, `reversed()` D,C,B |
| Deque | `Deque<String> deque = new ArrayDeque<>(List.of("B","C","D"));` | same methods and results as the list |
| LinkedHashSet | `SequencedSet<String> set = new LinkedHashSet<>(List.of("B","C","D"));` | `getFirst()` B, `getLast()` D, `addFirst("A")` A,B,C,D, `addLast("Z")` A,B,C,D,Z. **A set has no duplicates, so `addFirst("C")` finds the existing C and moves it to the new place:** C,A,B,D,Z. `removeFirst()` A,B,D,Z, `removeLast()` A,B,D, `reversed()` D,B,A |
| SortedSet | `SequencedSet<Integer> sortedSet = new TreeSet<>(Set.of(14,5,7));` | `getFirst()` 5, `getLast()` 14. **`addFirst()` and `addLast()` throw `UnsupportedOperationException`**, because a sorted set decides the position itself, so use `add()` instead: `add(2)` 2,5,7,14, `add(25)` 2,5,7,14,25. `removeFirst()` 5,7,14,25, `removeLast()` 5,7,14, `reversed()` 14,7,5 |
| LinkedHashMap | `SequencedMap<Integer,String> map = new LinkedHashMap<>(); map.put(100,"B"); map.put(200,"C"); map.put(300,"D");` | `firstEntry()` 100=B, `lastEntry()` 300=D, `putFirst(400,"A")` 400=A,100=B,200=C,300=D, `putLast(500,"Z")` ...,500=Z, `pollFirstEntry()` 100=B,200=C,300=D,500=Z, `pollLastEntry()` 100=B,200=C,300=D, `reversed()` 300=D,200=C,100=B |
| SortedMap | `SequencedMap<Integer,String> sortedMap = new TreeMap<>();` (sorted by keys) | `firstEntry()` 100=B, `lastEntry()` 300=D. **`putFirst()` / `putLast()` throw `UnsupportedOperationException`** (the map sorts the keys itself), use `put()`: `put(50,"A")` 50=A,100=B,200=C,300=D, `put(400,"Z")` ...,400=Z. `pollFirstEntry()`, `pollLastEntry()`, `reversed()` 300=D,200=C,100=B |

### Runnable demo (Java 21 or later)

```java
import java.util.*;

public class SeqDemo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>(List.of("B", "C", "D"));
        System.out.println(list.getFirst() + " " + list.getLast());      // B D
        list.addFirst("A"); list.addLast("Z");
        System.out.println(list);                                        // [A, B, C, D, Z]
        list.removeFirst(); list.removeLast();
        System.out.println(list + " reversed " + list.reversed());       // [B, C, D] reversed [D, C, B]

        SequencedSet<String> set = new LinkedHashSet<>(List.of("B", "C", "D"));
        set.addFirst("A"); set.addLast("Z");
        set.addFirst("C");                                               // existing C moves to the front
        System.out.println(set + " reversed " + set.reversed());

        SequencedSet<Integer> sorted = new TreeSet<>(Set.of(14, 5, 7));
        System.out.println(sorted.getFirst() + " " + sorted.getLast());  // 5 14
        try { sorted.addFirst(2); } catch (UnsupportedOperationException e) { System.out.println("UnsupportedOperationException"); }
        sorted.add(2); sorted.add(25);
        System.out.println(sorted + " reversed " + sorted.reversed());

        SequencedMap<Integer, String> map = new LinkedHashMap<>();
        map.put(100, "B"); map.put(200, "C"); map.put(300, "D");
        System.out.println(map.firstEntry() + " " + map.lastEntry());    // 100=B 300=D
        map.putFirst(400, "A"); map.putLast(500, "Z");
        System.out.println(map);
        map.pollFirstEntry(); map.pollLastEntry();
        System.out.println(map + " reversed " + map.reversed());

        SequencedMap<Integer, String> sm = new TreeMap<>(Map.of(100, "B", 200, "C", 300, "D"));
        try { sm.putFirst(50, "A"); } catch (UnsupportedOperationException e) { System.out.println("UnsupportedOperationException"); }
        sm.put(50, "A"); sm.put(400, "Z");
        System.out.println(sm + " reversed " + sm.reversed());
    }
}
```

Output:

```
B D
[A, B, C, D, Z]
[B, C, D] reversed [D, C, B]
[C, A, B, D, Z] reversed [Z, D, B, A, C]
5 14
UnsupportedOperationException
[2, 5, 7, 14, 25] reversed [25, 14, 7, 5, 2]
100=B 300=D
{400=A, 100=B, 200=C, 300=D, 500=Z}
{100=B, 200=C, 300=D} reversed {300=D, 200=C, 100=B}
UnsupportedOperationException
{50=A, 100=B, 200=C, 300=D, 400=Z} reversed {400=Z, 300=D, 200=C, 100=B, 50=A}
```

`reversed()` is a **view**, not a copy: changes made to the original show up in the reversed view and the other way round.

**In simple words:** collections which keep a fixed order (insertion order or sorted order) now share one set of method names for "first", "last", "add at the start/end", "remove from the start/end" and "give me the reverse". Collections whose order is not fixed (`HashSet`, `HashMap`, `PriorityQueue`) do not get these, as "first" would mean nothing for them.

---

<!-- nav -->
⬅ [39 Project Lombok](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/39_Project_Lombok_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [41 Java 17: Sealed Classes and Interfaces](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/41_Sealed_Classes_Notes.md) ➡
<!-- nav -->
