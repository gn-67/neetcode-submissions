#we create a double linked list to keep track of the least recently and most recently
#using left and right pointers to maintain the least used and most used
#we also will use a hashmap to store each key, and the value will point to the node which holds the key value
#we can create two helper functions to help facilitate this, insert and delete
#whenever we get a key, we should delete and insert it so its at th eriht end of our linked list
#whenever we are putting a key, we should delete if it already exists then insert with new value. if we now are passed capacity after adding the key (len hashmap > cap), we delete the lru, which is the node being pointed to by our left node

class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:


    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
    
    def insert(self, node):
        nxt = self.right
        prev = self.right.prev

        nxt.prev = node
        prev.next = node

        node.next = nxt
        node.prev = prev


    
    def remove(self, node):
        nxt = node.next
        prev = node.prev

        prev.next = nxt
        nxt.prev = prev
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            self.cache[key] = Node(key,value)
            self.insert(self.cache[key])
        else:
            self.cache[key] = Node(key, value)
            self.insert(self.cache[key])
        
        if len(self.cache) > self.capacity:
            LRU = self.left.next
            del self.cache[LRU.key]
            self.remove(LRU)
        
