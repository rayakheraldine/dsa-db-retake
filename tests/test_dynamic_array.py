import pytest
from algorithms.dynamic_array import DynamicArray

def test_empty():
    a = DynamicArray()
    assert len(a) == 0
    with pytest.raises(IndexError):
        a.get(0)

def test_append_and_grow():
    a = DynamicArray()
    for x in range(1, 6):
        a.append(x)
    assert len(a) == 5
    for i in range(5):
        assert a.get(i) == i + 1
    assert a._cap == 8

def test_set_and_get():
    a = DynamicArray()
    for x in range(5):
        a.append(x)
    a.set(2, 99)
    assert a.get(2) == 99
    with pytest.raises(IndexError):
        a.set(5, 100)

def test_pop_and_shrink():
    a = DynamicArray()
    for x in range(1, 9):
        a.append(x)
    for _ in range(6):
        a.pop()
    assert len(a) == 2
    assert a._cap == 4

def test_insert_and_delete():
    a = DynamicArray()
    for x in range(5):
        a.append(x)
    a.insert_at(2, 99)
    assert a.get(2) == 99
    assert len(a) == 6
    a.delete_at(2)
    assert a.get(2) == 2
    assert len(a) == 5
    with pytest.raises(IndexError):
        a.delete_at(5)

import random

def make(n):
    a = DynamicArray()
    for x in range(n):
        a.append(x)
    return a

# --- bug 3: capacity 0 ---
def test_zero_capacity():
    a = DynamicArray(0)
    a.append(1)
    assert a.get(0) == 1

# --- bug 1: pop returns the item ---
def test_pop_returns_items_in_reverse():
    a = make(5)
    assert [a.pop() for _ in range(5)] == [4, 3, 2, 1, 0]
    assert len(a) == 0

def test_pop_empty_raises():
    with pytest.raises(IndexError):
        DynamicArray().pop()

def test_pop_all_shrinks_to_one():
    a = make(16)
    while len(a):
        a.pop()
    assert a._cap == 1

# --- bug 2: insert_at bounds ---
def test_insert_at_front_middle_end():
    a = make(3)            # [0, 1, 2]
    a.insert_at(0, "f")    # [f, 0, 1, 2]
    a.insert_at(2, "m")    # [f, 0, m, 1, 2]
    a.insert_at(len(a), "e")
    assert [a.get(i) for i in range(len(a))] == ["f", 0, "m", 1, 2, "e"]

@pytest.mark.parametrize("i", [-1, 4, 10])
def test_insert_at_out_of_range(i):
    a = make(3)
    with pytest.raises(IndexError):
        a.insert_at(i, "x")

def test_insert_grows():
    a = make(4)            # full at cap 4
    a.insert_at(0, "x")
    assert a._cap == 8 and a.get(0) == "x" and len(a) == 5

def test_delete_shrinks():
    a = make(8)
    for _ in range(6):
        a.delete_at(0)
    assert [a.get(i) for i in range(len(a))] == [6, 7]
    assert a._cap < 8

@pytest.mark.parametrize("i", [-1, 3])
def test_get_out_of_range(i):
    with pytest.raises(IndexError):
        make(3).get(i)

# --- stress test against Python list ---
def test_random_ops_match_list():
    rng = random.Random(0)
    a, ref = DynamicArray(), []
    for _ in range(5000):
        op = rng.choice(["append", "pop", "insert", "delete", "set"])
        if op == "append":
            x = rng.randint(0, 99); a.append(x); ref.append(x)
        elif op == "pop" and ref:
            assert a.pop() == ref.pop()
        elif op == "insert":
            i = rng.randint(0, len(ref)); x = rng.randint(0, 99)
            a.insert_at(i, x); ref.insert(i, x)
        elif op == "delete" and ref:
            i = rng.randrange(len(ref))
            assert a.delete_at(i) == ref.pop(i)
        elif op == "set" and ref:
            i = rng.randrange(len(ref)); x = rng.randint(0, 99)
            a.set(i, x); ref[i] = x
            assert [a.get(i) for i in range(len(a))] == ref, op
    assert [a.get(i) for i in range(len(a))] == ref