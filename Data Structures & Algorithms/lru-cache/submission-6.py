class Node:
    def __init__(self, key, val) -> None:
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.left = Node(0, 0)
        self.right = Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        val = self.cache[key]
        self.remove(val)
        self.add(val)
        return val.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        self.cache[key] = Node(key, value)
        self.add(self.cache[key])

        if len(self.cache) > self.cap:
            LRU = self.left.next
            self.remove(LRU)
            del self.cache[LRU.key]
        
    def add(self, node):
        prev = self.right.prev
        next = self.right

        node.next = next
        node.prev = prev

        prev.next = node
        next.prev = node

    def remove(self, node):
        prev = node.prev
        next = node.next

        prev.next = next
        next.prev = prev