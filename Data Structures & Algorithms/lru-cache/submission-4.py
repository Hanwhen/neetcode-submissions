class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.kv = {}

    def get(self, key: int) -> int:
        if key not in self.kv:
            return -1
        val = self.kv[key]
        del self.kv[key]
        self.kv[key] = val
        return val
        

    def put(self, key: int, value: int) -> None:
        if key in self.kv:
            del self.kv[key]
        self.kv[key]=value
        if len(self.kv) > self.capacity:
            del self.kv[next(iter(self.kv))]

    
        
            
        
