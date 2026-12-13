class Node:
    def __init__(self,x):
        self.value = x
        self.next = None

    def later_node(self, i):
        node = self
        for _ in range(i):
            node = node.next
        return node



class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next

    def get_at(self,i):
        if i<0 or i>=self.size:
            raise IndexError("index out of range")
        return self.head.later_node(i).value

    def set_at(self,i,x):
        if i<0 or i>=self.size:
            raise IndexError("index out of range")
        self.head.later_node(i).value=x

    def insert_first(self,x):
        new_node = Node(x)
        if self.size == 0:
            self.tail = new_node
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at(self,i,x):
        if i==self.size:
            self.insert_last(x)
            return
        if i<0 or i>self.size:
            raise IndexError("index out of range")
        if i==0:
            self.insert_first(x)
            return
        new_node = Node(x)
        prev_node = self.head.later_node(i-1)
        new_node.next = prev_node.next
        prev_node.next = new_node
        self.size += 1

    def insert_last(self, x):
        if self.size == 0:
            self.insert_first(x)
            return
        new_node = Node(x)
        self.tail.next = new_node
        self.tail = new_node
        self.size += 1 

    def delete_first(self):
        if self.size==0:
            raise IndexError("delete from empty list")
        deleted_value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return deleted_value

    def delete_at(self,i):
        if i<0 or i>=self.size:
            raise IndexError("index out of range")
        if i==0:
            return self.delete_first()
        prev_node = self.head.later_node(i-1)
        deleted_value = prev_node.next.value
        prev_node.next = prev_node.next.next
        if prev_node.next is None:
            self.tail = prev_node 
        self.size -= 1
        return deleted_value

    def delete_last(self):
        return self.delete_at(self.size-1)

    #LeetCode: 206. Reverse Linked List
    def reverse(self):
        prev_node = None
        current_node = self.head
        self.tail = self.head
        while current_node:
            next_node = current_node.next
            current_node.next = prev_node
            prev_node = current_node
            current_node = next_node
        self.head = prev_node


