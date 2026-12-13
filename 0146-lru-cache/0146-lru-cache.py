class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.d={}
        self.r=-1
        

    def get(self, key: int) -> int:
        if key not in self.d:
            return -1
        else:
            self.d[key]=self.d.pop(key)
            return self.d[key]
        

    def put(self, key: int, value: int) -> None:
        if key in self.d:
            del self.d[key]
        elif len(self.d)==self.capacity:
            lru=list(self.d.keys())[0]
            del self.d[lru]
        self.d[key]=value

        


        
