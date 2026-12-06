# DSA & Databases Retake

My structured re-study of data structures, algorithms and databases. I'm a Technion Information Systems Engineering graduate (ML specialization) rebuilding my fundamentals for applied AI and software roles.

## What's here

- `algorithms/` – data structures I implement from scratch in Python
- `tests/` – pytest tests for those implementations
- `dsa/` – MIT 6.006 (Spring 2020) lecture notes and small exercises, by week
- `databases/` – notes from Harvard CS50 SQL
- `notes/` – my own notes on tools (shell, Git)

The notes are written in Obsidian, so the repo also holds the `.obsidian/` vault settings.

## Implemented data structures

### Dynamic array (`algorithms/dynamic_array.py`)

A resizable array backed by a fixed-size Python list, built without using `list.append` or `list.insert`.

| Operation | What it does | Time |
|-----------|--------------|------|
| `len(a)` | number of stored items | O(1) |
| `get(i)` / `set(i, x)` | read / overwrite index `i` (raises `IndexError` if out of range) | O(1) |
| `append(x)` | add to the end | O(1) amortized, O(n) worst case |
| `pop()` | remove the last item (raises `IndexError` if empty) | O(1) amortized, O(n) worst case |
| `insert_at(i, x)` | insert at `i`, shifting later items right | O(n) |
| `delete_at(i)` | remove index `i`, shifting later items left | O(n) |

Space: O(n). Capacity stays within a constant factor of the number of items.

**Design notes**

- **Grow by doubling.** When the array is full, capacity doubles and the items are copied over. A copy costs O(n), but it only happens after n cheap appends, so appends cost O(1) amortized.
- **Shrink at ¼ full, to ½.** After a removal, if the array is at most a quarter full, capacity halves. Shrinking at ¼ rather than ½ leaves room on both sides after a resize, so alternating append/pop at the boundary can't trigger a copy every time (thrashing). Capacity never goes below 1.

## Coming next

- Hash map
- Linked list
- Stack
- Queue

## Running the tests

Requires Python 3 and pytest (`python -m pip install pytest`). From the repo root, on Windows Git Bash (or any shell):

```bash
python -m pytest
```

`conftest.py` at the repo root lets pytest import from the repo root.

## Progress

| Week | Topic | Status |
|------|-------|--------|
| 1 | MIT 6.006 lectures 1–3 (algorithms, data structures, sorting), dynamic array, CS50 SQL lecture 0 | Done |

## How I work

Code is Python 3. I note time complexity in my code and README, and test implementations with pytest.
