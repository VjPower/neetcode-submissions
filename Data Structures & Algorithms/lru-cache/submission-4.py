class Node:
    def __init__(self, key, value):
        self.value = value 
        self.key = key 
        self.next = None 
        self.prev = None 

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = None 
        self.last = None 
        print("LRU Cache created")

    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self.detach(node)
            self.attach(node)
            return node.value 
        return -1
        
    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.detach(node)
            self.attach(node)
            return
        else:
            if self.capacity == len(self.cache.keys()):
                self.evict()
            node = Node(key, value)
            self.cache[node.key] = node
            self.attach(node)
            return 

    def print_cache(self):
        head = self.head 
        while head:
            print(f"({head.key}:{head.value})->", end="")
            head = head.next 
        print(None)
        return 

    def evict(self):
        head = self.head 
        if head.next:
            next = self.head.next 
            next.prev = None 
            self.head = next
        else:
            self.head = None 

        del self.cache[head.key]
        del head 

        return 

    def attach(self, node):
        if not self.head:
            self.head = node 
            self.last = node
            return 
        
        last = self.last 

        last.next = node 
        node.prev = last 
        node.next = None 

        self.last = node 
        

        return 

    def detach(self, node):
        if node.prev:
            prev = node.prev 
        else:
            prev = None 

        if node.next:
            next = node.next 
        else:
            next = None 

        if not prev and not next:
            self.head = None 
            self.last = None 
            return 
        
        if node == self.head:
            self.head = next 
        if node == self.last:
            self.last = prev

        if prev:
            prev.next = next 

        if next:
            next.prev = prev 

        return 