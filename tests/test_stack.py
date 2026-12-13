import pytest
from algorithms.stack import Stack

def test_stack():
    stack = Stack()
    assert stack.is_empty() == True

    stack.push(1)
    stack.push(2)
    stack.push(3)

    assert stack.is_empty() == False

    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1

    assert stack.is_empty() == True

    with pytest.raises(IndexError):
        stack.pop()

def test_stack_peek():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    assert stack.peek() == 3

    stack.pop()
    assert stack.peek() == 2

    stack.pop()
    assert stack.peek() == 1

    stack.pop()
    with pytest.raises(IndexError):
        stack.peek()  

def test_stack_is_empty():
    stack = Stack()
    assert stack.is_empty() == True

    stack.push(1)
    assert stack.is_empty() == False

    stack.pop()
    assert stack.is_empty() == True

def test_stack_push_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1

def test_stack_len():
    stack = Stack()
    assert len(stack) == 0

    stack.push(1)
    assert len(stack) == 1

    stack.push(2)
    assert len(stack) == 2

    stack.pop()
    assert len(stack) == 1

    stack.pop()
    assert len(stack) == 0

def test_stack_peek_after_push():
    stack = Stack()
    stack.push(1)
    assert stack.peek() == 1

    stack.push(2)
    assert stack.peek() == 2

    stack.push(3)
    assert stack.peek() == 3

    