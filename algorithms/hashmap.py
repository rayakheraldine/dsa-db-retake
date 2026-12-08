import random


class HashMap:
    def __init__(self, r=200):
        self._buckets=[[] for _ in range(8)]
        self._size = 0
        self._r = r 
        self.p=2**31-1
        self.a=random.randint(1,self.p-1)
        self._bounds()

    def _bounds(self):
        self.upper=len(self._buckets)*0.75
        self.lower=len(self._buckets)* 100*100 // (self._r * self._r)
    
    def __len__(self):
        return self._size

    def __iter__(self):
        for b in self._buckets:
            for key, value in b:
                yield key, value

    def _hash(self, key, m):
        return ((self.a * hash(key)) % self.p) % m

    def get(self, key):
        index = self._hash(key, len(self._buckets))
        bucket = self._buckets[index]
        for i, (k,v) in enumerate(bucket):
            if k == key:
                return v 
        raise KeyError(f"Key {key} not found in HashMap")

    def _resize(self, n):
        if n>= self.upper or n<= self.lower:
            f=self._r//100
            if self._r%100:f+=1
            m=max(1,n)*f
            A=[[] for _ in range(m)]
            for b in self._buckets:
                for k,v in b:
                    index=self._hash(k,m)
                    A[index].append((k,v))
            self._buckets=A
            self._bounds()

            

    def put(self, key, value):
        index = self._hash(key, len(self._buckets))
        bucket = self._buckets[index]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        self._resize(self._size)
        
    def delete(self, key):
        index = self._hash(key, len(self._buckets))
        bucket = self._buckets[index]
        for i, (k,v) in enumerate(bucket):
            if k == key:
                deleted = self._buckets[index].pop(i)
                self._size -= 1
                self._resize(self._size)
                return deleted
        raise KeyError(f"Key {key} not found in HashMap")    