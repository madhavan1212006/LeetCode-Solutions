class RandomizedSet:

    def __init__(self):
        self.arr=[]
        self.d={}

    def insert(self, val: int) -> bool:
        
        if val in self.d:
            return False
        else:
            self.arr.append(val)
            self.d[val]=len(self.arr)-1
            return True

    
    def remove(self, val: int) -> bool:
        if val not  in self.d:
            return False
        else:
            i=self.d[val]
            l=self.arr[-1]
            self.arr[i]=l
            self.d[l]=i
            self.arr.pop()
            del self.d[val]

            return True

        

    def getRandom(self) -> int:
        return random.choice(self.arr)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()