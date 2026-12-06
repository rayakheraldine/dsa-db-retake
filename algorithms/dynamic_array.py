class DynamicArray:
    def __init__(self, capacity=1):
        self._cap = capacity
        self._n = 0
        self._data = [None] * capacity
    def __len__(self): 
        return self._n
    
    def get(self, i):
        if i < 0 or i >= self._n:
            raise IndexError("index out of range")
        else:
            return self._data[i]
    
    def set(self, i, x):
        if i < 0 or i >= self._n:
            raise IndexError("index out of range")
        else:
            self._data[i] = x

    def append(self, x):
        if self._n == self._cap:
            self._resize(max(1, 2 * self._cap))
        self._data[self._n] = x
        self._n += 1
    
    def pop(self):        
        if self._n == 0:
            raise IndexError("pop from empty array")
        else:
            popped_value = self._data[self._n - 1]
            self._data[self._n - 1] = None
            self._n -= 1
            if self._n <= self._cap // 4 and self._cap > 1:
                self._resize(self._cap // 2)
            return popped_value
    
    def insert_at(self, i, x):# shift right, O(n)
        if i < 0 or i > self._n:
            raise IndexError("index out of range")  
        if self._n == self._cap:
            self._resize(max(1, 2 * self._cap))
        for j in range(self._n, i, -1):
            self._data[j] = self._data[j - 1]
        self._data[i] = x
        self._n += 1
    
    def delete_at(self, i):      # shift left, O(n)
        if i < 0 or i >= self._n:
            raise IndexError("index out of range")
        deleted_value = self._data[i]
        for j in range(i, self._n - 1):
            self._data[j] = self._data[j + 1]
        self._data[self._n - 1] = None
        self._n -= 1
        if self._n <= self._cap // 4 and self._cap > 1:
            self._resize(self._cap // 2)
        return deleted_value
    
        
    def _resize(self, new_cap):  # copy n items into a new list
        n = [None]*new_cap
        for i in range(self._n):
            n[i] = self._data[i]
        self._data = n
        self._cap = new_cap