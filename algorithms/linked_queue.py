from algorithms.linked_list import LinkedList

class Queue:
    def __init__(self):
        self._list = LinkedList()
    
    def is_empty(self):
        return len(self._list) == 0

    def enqueue(self, value):
        self._list.insert_last(value)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._list.delete_first()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._list.get_at(0)