import pytest
from algorithms.hashmap import HashMap

def test_empty():
    h = HashMap()
    assert len(h) == 0
    with pytest.raises(KeyError):
        h.get(0)