import pytest
from algorithms.linked_queue import Queue

def test_queue():
    queue = Queue()
    assert queue.is_empty() == True

    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    assert queue.is_empty() == False

    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3

    assert queue.is_empty() == True

    with pytest.raises(IndexError):
        queue.dequeue()

def test_queue_peek():
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    assert queue.peek() == 1

    queue.dequeue()
    assert queue.peek() == 2

    queue.dequeue()
    assert queue.peek() == 3

    queue.dequeue()
    with pytest.raises(IndexError):
        queue.peek()  

def test_queue_is_empty():
    queue = Queue()
    assert queue.is_empty() == True

    queue.enqueue(1)
    assert queue.is_empty() == False

    queue.dequeue()
    assert queue.is_empty() == True

def test_queue_enqueue_dequeue():
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3

def test_queue_multiple_operations():
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    assert queue.dequeue() == 1
    queue.enqueue(3)
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3