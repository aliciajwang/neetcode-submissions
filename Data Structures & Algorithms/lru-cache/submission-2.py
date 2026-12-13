class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.the_map = {}
        self.capacity = capacity
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def get(self, key: int) -> int:
        if key not in self.the_map:
            return - 1
        val = self.the_map.get(key).val
        self.remove(self.the_map.get(key))
        self.the_map[key] = self.add(key, val)

        return self.the_map.get(key).val

    def put(self, key: int, value: int) -> None:
        if key in self.the_map:
            self.remove(self.the_map.get(key))
        
        elif len(self.the_map) == self.capacity:
            self.remove(self.head.next)

        n = self.add(key, value)
        self.the_map[key] = n


    def add(self, key, val) -> Node:
        prev = self.tail.prev
        self.tail.prev = Node(key, val)
        prev.next = self.tail.prev
        self.tail.prev.next = self.tail
        self.tail.prev.prev = prev 

        return self.tail.prev

    def remove(self, node: Node): 
        del self.the_map[node.key]

        prev = node.prev
        prev.next = node.next
        prev.next.prev = prev

        

            
