# DSA & Databases Retake

Data structures implemented from scratch in Python, with tests, while I retake
algorithms (MIT 6.006) and databases (CS50 SQL).

## Implemented

| Structure | File | Operations | Complexity |
|---|---|---|---|
| Dynamic array | `algorithms/dynamic_array.py` | get, set, append, pop, insert_at, delete_at | get/set O(1); append/pop O(1) amortized; insert_at/delete_at O(n) |

### Dynamic array: design notes
- Backed by a fixed-size Python list; `append` on the built-in list is never used.
- Grows ×2 when full: n appends cause fewer than 2n copies, so append is O(1) amortized (O(n) worst case for a single resize).
- Shrinks to ½ capacity when ¼ full, which avoids grow/shrink thrashing when pops and appends alternate.
- Out-of-range indexes raise `IndexError` (negative indexes are not supported).

### Tests
- Unit tests for each operation and edge case: empty array, capacity 0, front/middle/end inserts, growing and shrinking.
- A randomized stress test runs 5,000 mixed operations against Python's `list` and checks they always match.

## Coming next
Hash map (separate chaining), linked list, stack, queue.

## Run the tests

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows (Git Bash); use .venv/bin/activate on macOS/Linux
pip install pytest
python -m pytest
```
