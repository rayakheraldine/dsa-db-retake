class DynamicArray:
    def __init__(self, capacity=1):
        self._cap = capacity
        self._n = 0
        self._data = [None] * capacity
    def __len__(self): 
        return self._n
    
    def get(self, i):
        if i < self._cap and i >=0 :
            return self._data[i]
        else:
            raise IndexError("index out of range")# IndexError if i is out of range
    
    def set(self, i, x):
        if i < self._cap and i >=0:
            self._data[i] = x
        else:
            raise IndexError("index out of range")# IndexError if i is out of range

    # def append(self, x):
           # if full: _resize(2 * cap)
    # def pop(self): ...         # if n <= cap // 4: _resize(cap // 2)
    # def insert_at(self, i, x): ...  # shift right, O(n)
    # def delete_at(self, i): ...     # shift left, O(n)
    # def _resize(self, new_cap): ...  # copy n items into a new list