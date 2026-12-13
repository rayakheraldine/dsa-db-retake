import pytest
from algorithms.linked_list import LinkedList

def test_empty():
    ll = LinkedList()
    assert len(ll) == 0
    with pytest.raises(IndexError):
        ll.get_at(0)

def test_insert_get():
    ll = LinkedList()
    ll.insert_first('a')
    ll.insert_last('b')
    ll.insert_at(1, 'c')
    assert len(ll) == 3
    assert ll.get_at(0) == 'a'
    assert ll.get_at(1) == 'c'
    assert ll.get_at(2) == 'b'
    with pytest.raises(IndexError):
        ll.get_at(3)

def test_set():
    ll = LinkedList()
    ll.insert_first('a')
    ll.insert_last('b')
    ll.set_at(1, 'c')
    assert ll.get_at(1) == 'c'
    with pytest.raises(IndexError):
        ll.set_at(2, 'd')   

def test_delete():
    ll = LinkedList()
    ll.insert_first('a')
    ll.insert_last('b')
    ll.insert_at(1, 'c')
    assert ll.delete_at(1) == 'c'
    assert len(ll) == 2
    assert ll.delete_first() == 'a'
    assert len(ll) == 1
    assert ll.delete_at(0) == 'b'
    assert len(ll) == 0
    with pytest.raises(IndexError):
        ll.delete_first()

def test_insert_at_bounds():
    ll = LinkedList()
    ll.insert_at(0, 'a')  # insert at start
    ll.insert_at(1, 'b')  # insert at end
    assert ll.get_at(0) == 'a'
    assert ll.get_at(1) == 'b'
    with pytest.raises(IndexError):
        ll.insert_at(-1, 'c')  # negative index
    with pytest.raises(IndexError):
        ll.insert_at(3, 'd')   # index greater than size

def test_delete_at_bounds():
    ll = LinkedList()
    ll.insert_first('a')
    ll.insert_last('b')
    with pytest.raises(IndexError):
        ll.delete_at(-1)  # negative index
    with pytest.raises(IndexError):
        ll.delete_at(2)   # index equal to size

def test_iter():
    ll = LinkedList()
    ll.insert_first('a')
    ll.insert_last('b')
    ll.insert_at(1, 'c')
    values = list(ll)
    assert values == ['a', 'c', 'b']    

def test_large_operations():
    ll = LinkedList()
    for i in range(5000):
        ll.insert_last(i)
    assert len(ll) == 5000
    for i in range(5000):
        assert ll.get_at(i) == i
    for i in range(500):
        ll.delete_at(0)
    assert len(ll) == 4500
    for i in range(4500):
        assert ll.get_at(i) == i + 500

def test_tail_after_delete_last():
    ll = LinkedList()
    for x in 'abc': ll.insert_last(x)
    assert ll.delete_last() == 'c'
    ll.insert_last('d')
    assert list(ll) == ['a', 'b', 'd']

def test_delete_last_empty():
    ll = LinkedList()
    with pytest.raises(IndexError):
        ll.delete_last()

def test_reverse():
    ll = LinkedList()
    for x in 'abc': ll.insert_last(x)
    ll.reverse()
    assert list(ll) == ['c', 'b', 'a']
    ll.reverse()
    assert list(ll) == ['a', 'b', 'c']