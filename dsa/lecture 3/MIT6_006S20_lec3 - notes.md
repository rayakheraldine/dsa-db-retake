- the set interface is a an object we can keep adding items to it that are not already in it(we can find them) such that each item is assigned a unique key.
- in python its a set/dictionary.
## implementation

- one way is to just store an array of objects that are in the set, in arbitrary order - not efficient (worst case linear, O(size of set) !
- **solution**: we need to store the objects in an increasing order by key.
- 