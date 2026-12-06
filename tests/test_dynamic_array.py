import pytest
from dynamic_array import DynamicArray

def test_empty():
    a = DynamicArray()
    assert len(a) == 0
    with pytest.raises(IndexError):
        a.get(0)