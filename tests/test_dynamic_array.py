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