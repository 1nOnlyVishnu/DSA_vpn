class LRUCache:

    class Node:
        def __init__(self, key: int, value: int):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashmap = {}
        self.head = self.Node(0,0)
        self.tail = self.Node(0,0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        # if key aint in map, then return -1
        if key not in self.hashmap:
            return -1
        # if key is present in the map, Remove the key from the Map and Remove the Node the DLL and move it to the right side using tail and return the Node's value
        else:
            self.remove_node(self.hashmap[key])
            self.add_to_tail(self.hashmap[key])
            # Node.prev.next = Node.next
            # Node.next.prev = Node.prev
        return self.hashmap[key].value
        
    def remove_node(self,node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def add_to_tail(self, node: Node) -> None:
        prev_node = self.tail.prev
        node.prev = prev_node
        node.next = self.tail
        prev_node.next = node
        self.tail.prev = node

    def put(self, key: int, value: int) -> None:
        # if node with this key and val is already present, then remove it from the map.
        if key in self.hashmap:
            self.remove_node(self.hashmap[key])
        # if node is not present, then create a node using DLL class
        new_node = self.Node(key, value)
        self.hashmap[key] = new_node

        if len(self.hashmap) > self.capacity:
            del self.hashmap[self.head.next.key]
            self.remove_node(self.head.next)
        self.add_to_tail(new_node)


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)