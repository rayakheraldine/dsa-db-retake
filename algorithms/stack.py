from algorithms.linked_list import LinkedList

class Stack:
    def __init__(self):
        self._list = LinkedList()

    def __len__(self):
        return len(self._list)

    def is_empty(self):
        return len(self._list) == 0

    def push(self, value):
        self._list.insert_first(value)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._list.delete_first()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._list.get_at(0)
    