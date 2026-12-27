class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.kv = {}

    def get(self, key: int) -> int:
        val = self.kv.get(key,-1)
        if val != -1:
            del self.kv[key]
            self.kv[key] = val
        return val
        

    def put(self, key: int, value: int) -> None:
        val = self.kv.get(key,-1)
        if val != -1:
            del self.kv[key]
        self.kv[key]=value
        if len(self.kv) > self.capacity:
            del self.kv[next(iter(self.kv))]

    
        
            
        
