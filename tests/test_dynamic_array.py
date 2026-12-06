import pytest
from dynamic_array import DynamicArray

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