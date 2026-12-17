class Node:
    def __init__(self, key, val):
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

        self.right.prev = self.left
        self.left.next = self.right

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        tmp = self.cache[key]
        self.remove(tmp)
        self.add(tmp)

        return tmp.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        self.cache[key] = Node(key, value)
        self.add(self.cache[key])

        if len(self.cache) > self.cap:
            front = self.left.next
            self.remove(front)
            del self.cache[front.key]
        
    def add(self, node):
        next = self.right
        prev = self.right.prev

        node.next = next
        node.prev = prev

        next.prev = node
        prev.next = node

    def remove(self, node):
        next = node.next
        prev = node.prev

        next.prev = prev
        prev.next = next