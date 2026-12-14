class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
       self.head = Node(None, None)
       self.tail = Node(None, None)
       self.head.next = self.tail
       self.tail.prev = self.head
       self.capacity = capacity
       self.m = {}
    
    def get(self, key: int) -> int:
        if key not in self.m:
            return -1

        res = self.m[key]
        val = res.val
        self.remove(res) #to implement
        n = self.add(key, val) #to implement
        self.m[key] = n
        return val

    def put(self, key: int, value: int) -> None:
        if key in self.m:
            self.remove(self.m[key])
        else:
            if len(self.m) == self.capacity:
                toRem = self.head.next
                self.remove(toRem)
                del self.m[toRem.key]

        n = self.add(key, value)
        self.m[key] = n

    def remove(self, node:Node):
        prev = node.prev
        prev.next = node.next
        node.next.prev = prev


    def add(self, key, val) -> Node:
        prev = self.tail.prev
        prev.next = Node(key, val)
        prev.next.prev= prev
        prev.next.next = self.tail
        self.tail.prev = prev.next

        return prev.next
       

  