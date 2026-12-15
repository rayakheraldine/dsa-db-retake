# DSA & Databases Retake
 
Data structures implemented from scratch in Python, with tests, while I retake
algorithms (MIT 6.006) and databases (CS50 SQL).
 
## Implemented
 
| Structure | File | Operations | Complexity |
|---|---|---|---|
| Dynamic array | `algorithms/dynamic_array.py` | get, set, append, pop, insert_at, delete_at | get/set O(1); append/pop O(1) amortized; insert_at/delete_at O(n) |
| Hash map | `algorithms/hashmap.py` | put, get, delete, len, iterate | put/get/delete O(1) expected (O(n) worst case if every key collides); resize O(n), amortized O(1) |
| Linked list | `algorithms/linked_list.py` | get_at, set_at, insert_first/at/last, delete_first/at/last, reverse, len, iterate | insert_first/delete_first/insert_last O(1); get_at/set_at/insert_at/delete_at O(i); delete_last O(n); reverse O(n) time, O(1) extra space |
| Stack | `algorithms/stack.py` | push, pop, peek, is_empty, len | all O(1) |
| Queue | `algorithms/linked_queue.py` | enqueue, dequeue, peek, is_empty | all O(1) |
 
### Dynamic array: design notes
- Backed by a fixed-size Python list; `append` on the built-in list is never used.
- Grows ×2 when full: n appends cause fewer than 2n copies, so append is O(1) amortized (O(n) worst case for a single resize).
- Shrinks to ½ capacity when ¼ full, which avoids grow/shrink thrashing when pops and appends alternate.
- Out-of-range indexes raise `IndexError` (negative indexes are not supported).
 
### Hash map: design notes
- Separate chaining: each bucket is a list of `(key, value)` tuples, so colliding keys share a bucket.
- Universal hashing: `((a * hash(key)) mod p) mod m`, with `p = 2^31 - 1` and `a` drawn at random once per map. No fixed input can be made to collide on purpose for every map.
- Grows when `n >= 0.75 * m` and shrinks when `n <= m / 4`. Both rebuild the table with about `2n` buckets (at least 1), so a full resize happens only after Θ(n) operations and put/delete stay O(1) amortized.
- `put` on an existing key replaces its value without changing the size.
- `get` and `delete` raise `KeyError` for a missing key. `delete` returns the removed `(key, value)` pair.
- Iterating over the map yields `(key, value)` pairs (in no particular order).
 
### Linked list: design notes
- Singly linked. Each `Node` holds a value and a `next` pointer.
- Keeps a `tail` pointer as well as `head`, so `insert_last` is O(1) instead of walking the whole list.
- `delete_last` is still O(n): to remove the tail I need the node before it, and a singly linked list can only get there by walking from the head.
- `later_node(i)` walks `i` steps with a loop, not recursion. A recursive version hits Python's recursion limit (about 1,000 frames) on long lists; the 5,000-element test would catch that.
- `reverse()` (LeetCode 206) flips the `next` pointers in one pass with three pointers (`prev`, `current`, `next`), then swaps `head` and `tail`. O(n) time, O(1) extra space.
- Out-of-range indexes and deletes from an empty list raise `IndexError`.
 
### Stack and queue: design notes
- Both wrap my `LinkedList` instead of a Python list.
- Stack pushes and pops at the head (`insert_first` / `delete_first`), so every operation is O(1).
- Queue enqueues at the tail (`insert_last`) and dequeues at the head (`delete_first`), also O(1) each. It doesn't dequeue from the tail, because `delete_last` is O(n) in a singly linked list.
- `pop`, `dequeue` and `peek` on an empty stack or queue raise `IndexError`.
 
### Hash map vs `dict`
 
| Operation | HashMap | dict | HashMap is slower by |
|---|---|---|---|
| insert | 0.323 s | 0.013 s | 24.7× |
| lookup | 0.108 s | 0.002 s | 47.0× |
 
Same asymptotic complexity, but `dict` is written in C and uses open addressing over a compact array, while this map runs every step in the Python interpreter and walks a list of tuples per bucket. Run it with `python -m benchmarks.bench_hashmap`.
 
### Tests
- Unit tests for each operation and edge case: empty array, capacity 0, front/middle/end inserts, growing and shrinking.
- A randomized stress test runs 5,000 mixed operations against Python's `list` and checks they always match.
- Hash map: put/get/update/delete, `KeyError` on missing keys, grow and shrink with 1,000 keys, 20 keys forced into one bucket (custom `__hash__`), iteration, and mixed key types (str, int, tuple).
- Linked list: insert/get/set/delete at the front, middle and end, index bounds, iteration, the tail pointer staying correct after `delete_last`, `reverse()` twice, and a 5,000-element test (insert, read every index, delete 500 from the front) that would fail if `later_node` were recursive.
- Stack and queue: LIFO/FIFO order, `peek`, `is_empty`, `len` (stack), interleaved operations, and `IndexError` on empty.
 
48 tests in total, all passing (`python -m pytest`).
 
## Coming next
_TODO: next topic from the plan._
 
## Run the tests
 
```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows (Git Bash); use .venv/bin/activate on macOS/Linux
pip install pytest
python -m pytest
```
 
