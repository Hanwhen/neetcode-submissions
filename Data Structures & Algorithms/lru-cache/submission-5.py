class LRUCache:

    def __init__(self, capacity: int):
        self.map = {}
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        val = self.map.get(key,-1)
        if val != -1:
            del self.map[key]
            self.map[key]=val
        return val

    def put(self, key: int, value: int) -> None:
        val = self.map.get(key,-1)
        if val != -1:
            del self.map[key]
        self.map[key] = value
        while len(self.map) > self.capacity:
            self.map.pop(next(iter(self.map)))