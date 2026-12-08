# HashMap, LinkedHashMap, TreeMap and Set (Java #25, #26, #27)

<!-- nav -->
⬅ [22–23–24 Java Collections Framework – Part 1, 2 and 3](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [28 Streams in Java 8](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md) ➡
<!-- nav -->

Source: https://drive.google.com/file/d/1gzU1W6i_KW8RLy4vVCFqQX5Wac_3tx3j/view?usp=drive_link

Continues from [22–24 Collections Framework](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md).

# Part 1 – Map

## 1. Map hierarchy and properties

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/25_26_27_HashMap_LinkedHashMap_Set_Notes-01.png)

`Map` is an interface and its implementations are:
- **HashMap:** does not maintain the order.
- **HashTable:** synchronized version of HashMap.
- **LinkedHashMap:** maintains the insertion order.
- **TreeMap:** sorts the data internally.

Properties of a map:
- It is an **object that maps keys to values**.
- It **cannot contain a duplicate key**.

**In simple words:** a Map is a dictionary. Give it a key, it gives you the value. Each key appears only once, putting the same key again overwrites the old value.

## 2. Methods available in the Map interface

| # | Method | Usage |
|---|---|---|
| 1 | `size()` | Returns the number of key-value mappings present |
| 2 | `isEmpty()` | Returns true if the map contains no key-value mapping, else false |
| 3 | `containsKey(Object key)` | Returns true if the given key is already present in the map, else false |
| 4 | `containsValue(Object value)` | Returns true if one or more keys are mapped to the specified value |
| 5 | `get(Object key)` | Returns the value to which this key is mapped |
| 6 | `put(K key, V value)` | If the map already has the same key, it **overwrites** the value with the new one. If the key is not present, it **adds** a new key-value mapping. |
| 7 | `remove(Object key)` | Removes the key-value mapping for the specified key |
| 8 | `putAll(Map<K,V> m)` | Inserts the mappings from the specified map into this map |
| 9 | `clear()` | Removes all the mappings from the map |
| 10 | `Set<K> keySet()` | Returns the Set view of the keys contained in the map. The Set is backed by the map, so changes in the map are reflected in the Set and vice versa. |
| 11 | `Collection<V> values()` | Returns the collection view of all the values |
| 12 | `Set<Map.Entry<K,V>> entrySet()` | Returns the set view of the mappings present in the map |
| 13 | `putIfAbsent(K key, V value)` | If the key already exists, returns the value already associated, else creates a new mapping with this key and value |
| 14 | `getOrDefault(key, defaultValue)` | If the key does not exist or the value is null, returns the default value |
| 15 | `Entry` sub-interface | `Entry` is the sub-interface of `Map`, accessed via `Map.Entry` |

Methods of `Map.Entry`:

| Method | Usage |
|---|---|
| `getKey()` | returns the key |
| `getValue()` | returns the value |
| `int hashCode()` | obtains the hashCode value |
| `boolean equals(Object o)` | used to compare the 2 objects |

## 3. HashMap

- **Can store a null key or value** (a HashTable does not allow a null key or value).
- Does **not maintain** the insertion order.
- It is **not thread safe** (use `ConcurrentHashMap` or `HashTable` for a thread safe HashMap implementation).
- **Time complexity:** add: amortized O(1), remove: amortized O(1), get: amortized O(1).

```java
import java.util.*;

public class HashMapExample {
    public static void main(String args[]) {

        Map<Integer, String> rollNumberVsNameMap = new HashMap<>();
        rollNumberVsNameMap.put(null, "TEST");
        rollNumberVsNameMap.put(0, null);
        rollNumberVsNameMap.put(1, "A");
        rollNumberVsNameMap.put(2, "B");

        // compute if present
        rollNumberVsNameMap.putIfAbsent(null, "test");       // key null already exists: not changed
        rollNumberVsNameMap.putIfAbsent(0, "ZERO");          // value of key 0 is null: set to ZERO
        rollNumberVsNameMap.putIfAbsent(3, "C");

        for (Map.Entry<Integer, String> entryMap : rollNumberVsNameMap.entrySet()) {
            Integer key = entryMap.getKey();
            String value = entryMap.getValue();
            System.out.println("Key: " + key + " value: " + value);
        }

        // isEmpty
        System.out.println("isEmpty(): " + rollNumberVsNameMap.isEmpty());                 // false
        // size
        System.out.println("size: " + rollNumberVsNameMap.size());                         // 5
        // containsKey
        System.out.println("containsKey(3): " + rollNumberVsNameMap.containsKey(3));       // true
        // get(key)
        System.out.println("get(1): " + rollNumberVsNameMap.get(1));                       // A
        // getOrDefault(key)
        System.out.println("get(9): " + rollNumberVsNameMap.getOrDefault(9, "default value"));   // default value
        // remove(key)
        System.out.println("remove(null): " + rollNumberVsNameMap.remove(null));           // TEST

        // keySet()
        for (Integer key : rollNumberVsNameMap.keySet()) {
            System.out.println("Key: " + key);
        }

        // values()
        Collection<String> values = rollNumberVsNameMap.values();
        for (String value : values) {
            System.out.println("value: " + value);
        }
    }
}
```

Output (the order of a HashMap is not guaranteed):

```
Key: null value: TEST
Key: 0 value: ZERO
Key: 1 value: A
Key: 2 value: B
Key: 3 value: C
isEmpty(): false
size: 5
containsKey(3): true
get(1): A
get(9): default value
remove(null): TEST
Key: 0 value: ZERO ... (the remaining entries)
```

## 4. LinkedHashMap

1. Helps to maintain the **insertion order**, or alternatively the **access order**.
2. Similar to HashMap, but it **also uses a doubly linked list**.

Take `map.put(1,"A"); map.put(21,"B"); map.put(23,"C"); map.put(141,"D"); map.put(25,"E");`

In a plain HashMap the entries sit in `Entry<K,V>[]` buckets and entries that land in the same bucket are chained with `next` (key 1 and 21 share a bucket, 23 and 25 share a bucket). A `LinkedHashMap` entry additionally carries **`before`** and **`after`** pointers which link all the entries in the order they were inserted.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/25_26_27_HashMap_LinkedHashMap_Set_Notes-02.png)

```java
import java.util.*;

public class LinkedHashMapExample {
    public static void main(String args[]) {
        System.out.println("----------below is LinkedHashMap output ------------");

        Map<Integer, String> map = new LinkedHashMap<>();
        map.put(1, "A");
        map.put(21, "B");
        map.put(23, "C");
        map.put(141, "D");
        map.put(25, "E");
        map.forEach((Integer key, String val) -> System.out.println(key + ":" + val));
        // 1:A  21:B  23:C  141:D  25:E   (insertion order)

        System.out.println("----------below is normal hash map output ------------");

        Map<Integer, String> map2 = new HashMap<>();
        map2.put(1, "A");
        map2.put(21, "B");
        map2.put(23, "C");
        map2.put(141, "D");
        map2.put(25, "E");
        for (Map.Entry<Integer, String> entry : map2.entrySet()) {
            System.out.println(entry.getKey() + ":" + entry.getValue());
        }
        // 1:A  21:B  23:C  25:E  141:D   (bucket order, not insertion order)
    }
}
```

**With ACCESS ORDER = true** (the most recently accessed entry moves to the end; useful to build an LRU cache):

```java
Map<Integer, String> map = new LinkedHashMap<>(16, .75F, true);   // initialCapacity, loadFactor, accessOrder
map.put(1, "A");
map.put(21, "B");
map.put(23, "C");
map.put(141, "D");
map.put(25, "E");

// accessing some data
map.get(23);
map.forEach((Integer key, String val) -> System.out.println(key + ":" + val));
// 1:A  21:B  141:D  25:E  23:C     (23 moved to the end after it was accessed)
```

- **Time complexity** is the same as HashMap: average O(1).
- It is **not thread safe** and there is no thread safe version available for it, so we have to explicitly make it thread safe like this:

```java
Map<Integer, String> map2 = Collections.synchronizedMap(new LinkedHashMap<>());
```

## 5. TreeMap

- The map is **sorted according to the natural ordering of its key**, or by a **Comparator** provided during map creation.
- It is based on a **Red-Black tree** (a self balancing binary search tree).
- **O(log n)** time complexity for insert, remove and get operations.
- Hierarchy: `Map` → `SortedMap` → `NavigableMap` → `TreeMap`.

```java
import java.util.*;

public class TreeMapExample {
    public static void main(String args[]) {

        Map<Integer, String> map1 = new TreeMap<>((Integer key1, Integer key2) -> key2 - key1);
        map1.put(21, "SJ");
        map1.put(11, "PJ");
        map1.put(13, "KJ");
        map1.put(5, "TJ");
        // decreasing order
        map1.forEach((Integer key, String value) -> System.out.println(key + ":" + value));
        // 21:SJ  13:KJ  11:PJ  5:TJ

        System.out.println("______________________________");
        Map<Integer, String> map2 = new TreeMap<>();
        map2.put(21, "SJ");
        map2.put(11, "PJ");
        map2.put(13, "KJ");
        map2.put(5, "TJ");
        // increasing order
        map2.forEach((Integer key, String value) -> System.out.println(key + ":" + value));
        // 5:TJ  11:PJ  13:KJ  21:SJ
    }
}
```

**How the tree is stored.** Each node holds `Left | Parent | Key | Value | Right`. Put `4/"SJ"`, then `1/"PJ"`, then `5/"KJ"`: 4 becomes the root (parent = null), 1 goes to its left (smaller), 5 goes to its right (bigger).

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/25_26_27_HashMap_LinkedHashMap_Set_Notes-03.png)

### Methods available in the `SortedMap` interface

| # | Method | Meaning |
|---|---|---|
| 1 | `SortedMap<K,V> headMap(K toKey)` | all entries with key **less than** `toKey` |
| 2 | `SortedMap<K,V> tailMap(K fromKey)` | all entries with key **greater than or equal to** `fromKey` |
| 3 | `K firstKey()` | the smallest key |
| 4 | `K lastKey()` | the biggest key |

```java
SortedMap<Integer, String> map2 = new TreeMap<>();
map2.put(21, "SJ");
map2.put(11, "PJ");
map2.put(13, "KJ");
map2.put(5, "TJ");

System.out.println(map2.headMap(13));    // {5=TJ, 11=PJ}
System.out.println(map2.tailMap(13));    // {13=KJ, 21=SJ}
System.out.println(map2.firstKey());     // 5
System.out.println(map2.lastKey());      // 21
```

### Methods available in the `NavigableMap` interface

Take: `NavigableMap<Integer,String> map = new TreeMap<>();` with `1=A, 21=B, 23=C, 141=D, 25=E` (sorted: 1, 21, 23, 25, 141).

| # | Method | Example and meaning |
|---|---|---|
| 1 | `Map.Entry<K,V> lowerEntry(K key)` | `lowerEntry(23)` → `21,B`. The entry whose key is **less than** the key. null if none. |
| 2 | `K lowerKey(K key)` | `lowerKey(23)` → `21`. Only the key. |
| 3 | `Map.Entry<K,V> floorEntry(K key)` | `floorEntry(24)` → `23,C`; `floorEntry(23)` → `23,C`. The entry **less than or equal** to the key. |
| 4 | `K floorKey(K key)` | `floorKey(24)` → `23`; `floorKey(23)` → `23` |
| 5 | `Map.Entry<K,V> ceilingEntry(K key)` | `ceilingEntry(23)` → `23,C`; `ceilingEntry(24)` → `25,E`. The entry **greater than or equal** to the key. |
| 6 | `K ceilingKey(K key)` | `ceilingKey(23)` → `23`; `ceilingKey(24)` → `25` |
| 7 | `Map.Entry<K,V> higherEntry(K key)` | `higherEntry(23)` → `25,E`; `higherEntry(25)` → `141,D`. The entry **greater than** the key. |
| 8 | `K higherKey(K key)` | `higherKey(23)` → `25`; `higherKey(25)` → `141` |
| 9 | `Map.Entry<K,V> firstEntry()` | `1,A`, the least entry in the map |
| 10 | `Map.Entry<K,V> lastEntry()` | `141,D`, the biggest entry in the map |
| 11 | `Map.Entry<K,V> pollFirstEntry()` | `1,A`. Removes and returns the least entry, so 1 is now removed from the map. |
| 12 | `Map.Entry<K,V> pollLastEntry()` | `141,D`. Removes and returns the biggest entry. |
| 13 | `NavigableMap<K,V> descendingMap()` | reverses the map and returns it |
| 14 | `NavigableSet<K> navigableKeySet()` | `[1, 21, 23, 25, 141]` (ascending if the TreeMap is ascending) |
| 15 | `NavigableSet<K> descendingKeySet()` | `[141, 25, 23, 21, 1]` |
| 16 | `NavigableMap<K,V> headMap(K toKey, boolean inclusive)` | `headMap(23, true)` → `{1=A, 21=B, 23=C}` |
| 17 | `NavigableMap<K,V> tailMap(K fromKey, boolean inclusive)` | `tailMap(23, true)` → `{23=C, 25=E, 141=D}` |

```java
NavigableMap<Integer, String> map = new TreeMap<>();
map.put(1, "A"); map.put(21, "B"); map.put(23, "C"); map.put(141, "D"); map.put(25, "E");

System.out.println(map.lowerEntry(23));       // 21=B
System.out.println(map.floorKey(24));         // 23
System.out.println(map.ceilingEntry(24));     // 25=E
System.out.println(map.higherKey(25));        // 141
System.out.println(map.headMap(23, true));    // {1=A, 21=B, 23=C}
System.out.println(map.tailMap(23, true));    // {23=C, 25=E, 141=D}
System.out.println(map.descendingKeySet());   // [141, 25, 23, 21, 1]
System.out.println(map.pollFirstEntry());     // 1=A  (removed)
```

## 6. Quick comparison of the maps

| Map | Order | Null key / value | Thread safe | Internally |
|---|---|---|---|---|
| HashMap | none | one null key, null values | No (`ConcurrentHashMap`) | buckets (hash table) |
| HashTable | none | not allowed | Yes | buckets, synchronized |
| LinkedHashMap | insertion (or access) order | allowed | No (`Collections.synchronizedMap`) | buckets + doubly linked list |
| TreeMap | sorted by key | no null key | No | Red-Black tree, O(log n) |

# Part 2 – Set

## 7. Set

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/22_23_24_Collections_Framework_Notes-01.png)

**Few properties of Set:**
1. A collection of objects, but it **does not contain duplicate values** (and only **one `null`** value can be inserted).
2. Unlike List, a Set is **not an ordered collection**, which means the objects inside the set do not follow the insertion order.
3. Unlike List, a Set **cannot be accessed via index**.

**What methods does the Set interface contain?** All methods which are declared in the `Collection` interface, and generally only those are available in the `Set` interface. **No new method specific to Set is added.**

Behaviours worth noting on the `Collection` methods:

| Method | In a Set |
|---|---|
| `add(E element)` | Returns true after it inserts the element in the set, **only if the element is not already present**. If the same value is already present, it returns false. |
| `addAll(Collection c)` | Performs a **UNION** of 2 sets. `set1 = [12, 11, 33, 4]`, `set2 = [11, 9, 88, 10, 5, 12]` → `set1 + set2 = [12, 11, 33, 4, 9, 88, 10, 5]` |
| `removeAll(Collection c)` | Performs a **DIFFERENCE** of 2 sets: deletes the values from the set which are present in the other set. `set1 - set2 = [33, 4]` |
| `retainAll(Collection c)` | Performs an **INTERSECTION** of 2 sets: keeps the elements which are present in both. `set1 ∩ set2 = [12, 11]` |

The other methods (`size`, `isEmpty`, `contains`, `toArray`, `remove`, `clear`, `equals`, `stream`, `parallelStream`, `iterator`) work as in the Collection table.

![Diagram](https://raw.githubusercontent.com/notnotnithin/Java-Detail-Notes/main/Notes/diagrams/25_26_27_HashMap_LinkedHashMap_Set_Notes-04.png)

## 8. HashSet

- **Data structure used: HashMap.** `HashMap<E, Object> map = new HashMap<>();`
- During the `add` method invocation, it stores the element in the **key** part and in the value it stores a **dummy object**: `map.put(element, new Object())`.
- **No guarantee that the order will remain constant.**
- HashSet is **not thread safe.** The `newKeySet` method present in the `ConcurrentHashMap` class is used to create a thread safe Set.
- Two values can land on the same hash (a collision). A HashMap handles that by chaining entries in the same bucket, and it grows (resizes) when the number of entries crosses the load factor (0.75 by default).

```java
import java.util.*;

public class SetExample {
    public static void main(String args[]) {
        Set<Integer> set1 = new HashSet<>();
        set1.add(12);
        set1.add(11);
        set1.add(33);
        set1.add(4);

        Set<Integer> set2 = new HashSet<>();
        set2.add(11);
        set2.add(9);
        set2.add(88);
        set2.add(10);
        set2.add(5);
        set2.add(12);

        // UNION of 2 sets
        set1.addAll(set2);
        System.out.println("after union:");
        set1.forEach((Integer val) -> System.out.println(val));
        // 33 4 5 88 9 10 11 12

        // INTERSECTION of 2 sets
        set1 = new HashSet<>();
        set1.add(12);
        set1.add(11);
        set1.add(33);
        set1.add(4);
        set1.retainAll(set2);
        System.out.println("after Intersection:");
        set1.forEach((Integer val) -> System.out.println(val));
        // 11 12

        // DIFFERENCE of 2 sets
        set1 = new HashSet<>();
        set1.add(12);
        set1.add(11);
        set1.add(33);
        set1.add(4);
        set1.removeAll(set2);
        System.out.println("after Difference:");
        set1.forEach((Integer val) -> System.out.println(val));
        // 33 4
    }
}
```

| Collection | Thread safe | Maintains insertion order | Null allowed | Duplicates allowed | Thread-safe version |
|---|---|---|---|---|---|
| HashSet | No | No | Yes (only one) | No | `ConcurrentHashMap.newKeySet()` |

**Thread-safe set**, and the problem without it (adding while iterating):

```java
// Without thread safety: adding an element while iterating fails
Set<Integer> set1 = new HashSet<>();
set1.add(11); set1.add(12); set1.add(13); set1.add(14);
Iterator<Integer> iterator = set1.iterator();
while (iterator.hasNext()) {
    int val = iterator.next();
    if (val == 13) {
        iterator.remove();      // removing through the iterator is fine
        set1.add(9);            // adding to the set directly while iterating
    }
}
// Exception in thread "main" java.util.ConcurrentModificationException

// Thread safe version
ConcurrentHashMap concurrentHashMap = new ConcurrentHashMap<Integer, Object>();
Set<Integer> threadSafeSet = ConcurrentHashMap.newKeySet();
threadSafeSet.add(1);
threadSafeSet.add(2);
Iterator<Integer> it = threadSafeSet.iterator();
while (it.hasNext()) {
    int val = it.next();
    if (val == 13) {
        it.remove();
        threadSafeSet.add(9);   // allowed
    }
}
threadSafeSet.forEach((Integer v) -> System.out.println(v));
```

**Time complexity:** add: O(1), remove: amortized O(1), contains: amortized O(1).

## 9. LinkedHashSet

- Internally it uses **LinkedHashMap**.
- **Maintains the insertion order** of the elements.
- It is **not thread safe**: make it so with `Collections.synchronizedSet(new LinkedHashSet<>())`.

```java
import java.util.*;

public class LinkedHashSetExample {
    public static void main(String args[]) {

        Set<Integer> intSet = new LinkedHashSet<>();
        intSet.add(2);
        intSet.add(77);
        intSet.add(82);
        intSet.add(63);
        intSet.add(5);

        Iterator<Integer> iterable = intSet.iterator();
        while (iterable.hasNext()) {
            int val = iterable.next();
            System.out.println(val);       // 2 77 82 63 5 (insertion order)
        }
    }
}
```

## 10. TreeSet

- Internally it uses **TreeMap**.
- It **cannot store a null value**.
- Elements come out **sorted** (natural order, or the Comparator you pass).

```java
import java.util.*;

public class SetExample2 {
    public static void main(String args[]) {

        Set<Integer> treeSet = new TreeSet<>();
        treeSet.add(2);
        treeSet.add(77);
        treeSet.add(82);
        treeSet.add(63);
        treeSet.add(5);

        Iterator<Integer> iterable2 = treeSet.iterator();
        while (iterable2.hasNext()) {
            int val = iterable2.next();
            System.out.println(val);       // 2 5 63 77 82 (sorted)
        }
    }
}
```

**In simple words:** a Set is a bag of unique things. `HashSet` is the fastest and keeps no order, `LinkedHashSet` remembers the order you added them, `TreeSet` always keeps them sorted. Each one is just the matching Map (`HashMap`, `LinkedHashMap`, `TreeMap`) with the keys used as the set elements.

---

<!-- nav -->
⬅ [22–23–24 Java Collections Framework – Part 1, 2 and 3](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/22_23_24_Collections_Framework_Notes.md) · [Index](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/00_Java_Index.md) · [28 Streams in Java 8](https://github.com/notnotnithin/Java-Detail-Notes/blob/main/Notes/28_Streams_Notes.md) ➡
<!-- nav -->
