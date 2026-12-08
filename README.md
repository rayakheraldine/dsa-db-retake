# DSA & Databases Retake

Data structures implemented from scratch in Python, with tests, while I retake
algorithms (MIT 6.006) and databases (CS50 SQL).

## Implemented

| Structure | File | Operations | Complexity |
|---|---|---|---|
| Dynamic array | `algorithms/dynamic_array.py` | get, set, append, pop, insert_at, delete_at | get/set O(1); append/pop O(1) amortized; insert_at/delete_at O(n) |
| Hash map | `algorithms/hashmap.py` | put, get, delete, len, iterate | put/get/delete O(1) expected (O(n) worst case if every key collides); resize O(n), amortized O(1) |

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

## Coming next
Linked list, stack, queue.

## Run the tests

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows (Git Bash); use .venv/bin/activate on macOS/Linux
pip install pytest
python -m pytest
```
