class MyHashSet:

    def __init__(self):
        self.data = [None]*20011

    def add(self, key: int) -> None:
        keyy = key%20011
        i=1
        while True:
            if(self.data[keyy] is None):
                self.data[keyy]=key
                break
            elif(self.data[keyy] == key):
                break
            else:
                keyy=(key+i*i)%20011
                i+=1

    def remove(self, key: int) -> None:
        keyy = key%20011
        i=1
        while True:
            if(self.data[keyy]==key):
                self.data[keyy]=-1
                break
            elif(self.data[keyy] is None):
                break
            else:
                keyy = (key+i*i)%20011
                i+=1

    def contains(self, key: int) -> bool:
        keyy = key%20011
        i=1
        while True:
            if(self.data[keyy]==key):
                return True
            elif self.data[keyy] is None:
                return False
            else:
                keyy = (key+i*i)%20011
                i+=1

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)