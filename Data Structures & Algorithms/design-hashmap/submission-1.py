class MyHashMap:

    def __init__(self):
        self.key = [None]*20011   
        self.value = [None]*20011    

    def put(self, key: int, value: int) -> None:
      keyy = key%20011
      i=1
      while True:
        if self.key[keyy] is None:
           self.key[keyy]=key
           self.value[keyy]=value
           break
        elif self.key[keyy]==key:
            self.value[keyy]=value
            break   
        else:
            keyy = (key+i*i)%20011
            i+=1    

    def get(self, key: int) -> int:
      keyy = key%20011
      i=1
      while True:
        if self.key[keyy] ==key:
            return self.value[keyy]
        elif self.key[keyy]is None:
            return -1
        else:
            keyy = (key+i*i)%20011
            i+=1    
        
    def remove(self, key: int) -> None:
        keyy = key%20011
        i=1
        while True:
            if self.key[keyy]==key:
                self.key[keyy]=-1
                self.value[keyy]=-1
                break
            elif self.key[keyy] is None:
                break
            else:
                keyy = (key+i*i)%20011
                i+=1

           
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)