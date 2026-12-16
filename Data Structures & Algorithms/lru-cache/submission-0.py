class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        head = Node(0, 0)
        tail = Node(0, 0)
        head.next = tail
        tail.prev = head

        self.head = head
        self.tail = tail

    # 0 <-> 1 <-> 2 <-> 3 <-> 0
    # 0 -> 4
    # 4 <- 0
    # 4 -> 1
    # 1 <- 4
     
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.add(node)
        return node.val
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add(node)
            return
        

        if len(self.cache) >= self.cap:
            evicted = self.tail.prev
            self.remove(evicted)
            del self.cache[evicted.key]

        node = Node(key, value)
        self.add(node)
        self.cache[key] = node


    def remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        node.next = None
        node.prev = None

    def add(self, node: Node) -> None:
        head = self.head
        node.next = head.next
        head.next.prev = node
        head.next = node
        node.prev = head
        
