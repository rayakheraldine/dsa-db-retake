import pytest
from algorithms.hashmap import HashMap

def test_empty():
    h = HashMap()
    assert len(h) == 0
    with pytest.raises(KeyError):
        h.get(0)

def test_put_get():
    h = HashMap()
    h.put(1, 'a')
    h.put(2, 'b')
    assert h.get(1) == 'a'
    assert h.get(2) == 'b'
    with pytest.raises(KeyError):
        h.get(3)

def test_update():
    h = HashMap()
    h.put(1, 'a')
    h.put(1, 'b')
    assert len(h) == 1
    assert h.get(1) == 'b'

def test_delete():
    h = HashMap()
    h.put(1, 'a')
    h.put(2, 'b')
    h.delete(1)
    assert len(h) == 1
    with pytest.raises(KeyError):
        h.get(1)
    assert h.get(2) == 'b'
    with pytest.raises(KeyError):
        h.delete(99)

def test_resize():
    h = HashMap()
    for i in range(1000):
        h.put(i, str(i))
    assert len(h) == 1000

    for i in range(1000):
        assert h.get(i) == str(i)
    before = len(h._buckets)
    for i in range(990):
        h.delete(i)
    assert len(h) == 10
    assert len(h._buckets) < before
    for i in range(990, 1000):
        assert h.get(i) == str(i)

class Bad:
    def __init__(self, id):
        self.id = id
    def __hash__(self):
        return 1                      # every key collides
    def __eq__(self, other):
        return isinstance(other, Bad) and self.id == other.id

def test_collisions():
    m = HashMap()
    keys = [Bad(i) for i in range(20)]
    for i, k in enumerate(keys):
        m.put(k, i)
    assert len(m) == 20
    for i, k in enumerate(keys):
        assert m.get(Bad(i)) == i     # a new object with the same id must match
    m.delete(Bad(5))
    # your turn: assert Bad(5) is gone and the other 19 are still there
    with pytest.raises(KeyError):
        m.get(Bad(5))
    for i in range(20):
        if i != 5:
            assert m.get(Bad(i)) == i

def test_iter():
    m = HashMap()
    for i in range(5):
        m.put(i, str(i))
    items = list(m)
    assert len(items) == 5
    for k, v in items:
        assert v == str(k)
    assert {k for k, _ in m} == set(range(5))

def test_types():
    m = HashMap()
    m.put("key", "value")
    assert m.get("key") == "value"
    m.put(42, "answer")
    assert m.get(42) == "answer"
    m.put((1, 2), "tuple")
    assert m.get((1, 2)) == "tuple"