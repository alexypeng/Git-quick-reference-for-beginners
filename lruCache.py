class LRUCache(object):
    def __init__(self, capacity):
        self.history = []
        self.cache = defaultdict(int)
        self.cap = capacity
    
    def get(self, key):
        if key in self.cache:
            self.history.remove(key)
            self.history.append(key)
            return self.cache[key]
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self.history.remove(key)
        elif len(self.cache) == self.cap:
            for item in self.history:
                if item in self.cache:
                    del self.cache[item]
                    self.history.remove(item)
                    break
            
        self.history.append(key)
        self.cache[key] = value