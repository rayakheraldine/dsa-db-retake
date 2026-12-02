## Lecture 2: Data Structures

## Data Structure Interfaces

- A data structure is a way to store data, with algorithms that support operations on the data

- Collection of supported operations is called an interface (also API or ADT)

- Interface is a specification: what operations are supported (the problem!)

- Data structure is a representation: how operations are supported (the solution!)

- In this class, two main interfaces: Sequence and Set

## Sequence Interface (L02, L07)

- Maintain a sequence of items (order is extrinsic)
- " Ex: (x0, x1, x2, . . . , xný1) (zero indexing)
- (use n to denote the number of items stored in the data structure)
- Supports sequence operations:

| Container | build(X)        | given an iterable X, build sequence from items in X  |
| --------- | --------------- | ---------------------------------------------------- |
|           | len()           | return the number of stored items                    |
| Static    | iter_seq()      | return the stored items one-by-one in sequence order |
|           | get_at(i)       | return the ith item                                  |
|           | set_at(i, x)    | replace the ith item with x                          |
| Dynamic   | insert_at(i, x) | add x as the ith item                                |
|           | delete_at(i)    | remove and return the ith item                       |
|           | insert_first(x) | add x as the first item                              |
|           | delete_first()  | remove and return the first item                     |
|           | insert_last(x)  | add x as the last item                               |
|           | delete_last()   | remove and return the last item                      |

- Special case interfaces:

```
stack|insert_last(x) and delete_last()
queue|insert_last(x) and delete_first()
```

**key** : word RAM model of computation:
- memory  = array of w-bit words 
- "array" = consecutive chunk of memory meaning 
	-> if i want to access the array[i] = memory [adress(array)+i].
	array access is O(1).
- assume w $>=$ log n

## Set Interface (L03-L08)

- Sequence about extrinsic order, set is about intrinsic order
- Maintain a set of items having unique keys (e.g., item x has key x.key)
- (Set or multi-set? We restrict to unique keys for now.)
- Often we let key of an item be the item itself, but may want to store more info than just key
- Supports set operations:

| Container | build(X)     | given an iterable X, build sequence from items in X              |
| --------- | ------------ | ---------------------------------------------------------------- |
|           | len()        | return the number of stored items                                |
| Static    | find(k)      | return the stored item with key k                                |
| Dynamic   | insert(x)    | add x to set (replace item with key x.key if one already exists) |
|           | delete(k)    | remove and return the stored item with key k                     |
| Order     | iter_ord()   | return the stored items one-by-one in key order                  |
|           | find_min()   | return the stored item with smallest key                         |
|           | find_max()   | return the stored item with largest key                          |
|           | find_next(k) | return the stored item with smallest key larger than k           |
|           | find_prev(k) | return the stored item with largest key smaller than k           |

- Special case interfaces:
dictionary set without the Order operations
- In recitation, you will be asked to implement a Set, given a Sequence data structure.

## Linked List Sequence
- Pointer data structure (this is not related to a Python “list”)
- Each item stored in a node which contains a pointer to the next node in sequence

| item | next |
| ---- | ---- |

- Each node has two fields: node.item and node.next
- Can manipulate nodes simply by relinking pointers!
- Maintain pointers to the first node in sequence (called the head)
- Can now insert and delete from the front in Θ(1) time! Yay!
- (Inserting/deleting efficiently from back is also possible; you will do this in PS1)
- But now get_at(i) and set_at(i, x) each take O(n) time... :(
- Can we get the best of both worlds? Yes! (Kind of...)

|             |               |             | Operation, Worst Case O(·) |                |                 |
| :---------: | :-----------: | :---------: | :------------------------: | :------------: | :-------------: |
|    Data     | **Container** | **Static**  |                            |  **Dynamic**   |                 |
|  Structure  |   build(X)    |  get_at(i)  |      insert_first(x)       | insert_last(x) | insert_at(i, x) |
|             |               | set_at(i,x) |       delete_first()       | delete_last()  |  delete_at(i)   |
| Linked List |       n       |      n      |             1              |       n        |        n        |
## Static Array Sequence

- Array is great for static operations! get_at(i) and set_at(i, x) in Θ(1) time!
- But not so great at dynamic operations...
- (For consistency, we maintain the invariant that array is full)
- Then inserting and removing items requires:
- `reallocating` the array
- `shifting` all items after the modified item

|           |               |             | Operation, Worst Case O(·) |                |                 |
| :-------: | :-----------: | :---------: | :------------------------: | :------------: | :-------------: |
|   Data    | **Container** | **Static**  |                            |  **Dynamic**   |                 |
| Structure |   build(X)    |  get_at(i)  |      insert_first(x)       | insert_last(x) | insert_at(i, x) |
|           |               | set_at(i,x) |       delete_first()       | delete_last()  |  delete_at(i)   |
|   Array   |       n       |      1      |             n              |       n        |        n        |
## Dynamic Array Sequence 

- Make an array efficient for last dynamic operations

- Python “list” is a dynamic array

- Idea! Allocate extra space so reallocation does not occur with every dynamic operation

- Fill ratio: 0 ≤ r ≤ 1 the ratio of items to space

- Whenever array is full (r = 1), allocate Θ(n) extra space at end to fill ratio ri (e.g., 1/2)

- Will have to insert Θ(n) items before the next reallocation

- A single operation can take Θ(n) time for reallocation

- However, any sequence of Θ(n) operations takes Θ(n) time

- So each operation takes Θ(1) time “on average”


## Amortized Analysis

- Data structure analysis technique to distribute cost over many operations

- Operation has amortized cost T (n) if k operations cost at most ≤ kT (n)

- “T (n) amortized” roughly means T (n) “on average” over many operations

- Inserting into a dynamic array takes Θ(1) amortized time 

- More amortization analysis techniques in 6.046!

## Dynamic Array Deletion

- Delete from back? Θ(1) time without effort, yay!

- However, can be very wasteful in space. Want size of data structure to stay Θ(n)

- Attempt: if very empty, resize to r = 1. Alternating insertion and deletion could be bad...

- Idea! When r < rd, resize array to ratio ri where rd < ri (e.g., rd = 1/4, ri = 1/2)

- Then Θ(n) cheap operations must be made before next expensive resize

- Can limit extra space usage to (1 + ε)n for any ε > 0 (set rd = 1 , ri = rd+1 ) 1+ε 2

- Dynamic arrays only support dynamic last operations in Θ(1) time

- Python List append and pop are amortized O(1) time, other operations can be O(n)!

- (Inserting/deleting efficiently from front is also possible; you will do this in PS1)


MIT OpenCourseWare https://ocw.mit.edu [URL 🔗](https://ocw.mit.edu)

6.006 Introduction to Algorithms

Spring 2020

For information about citing these materials or our Terms of Use, visit: https://ocw.mit.edu/terms [URL 🔗](https://ocw.mit.edu/terms)
