class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity # stores temporary variable "capacity" into permanent object self.capacity
        self.length = 0 # how many real numbers are in the array which isw 0 to resemble an empty array. 
        self.arr = [0] * capacity # [0,0,0,0] where capacity = 4. capacity is always > 0.

    def getSize(self) -> int:
        return self.length #number of real elements
    
    def getCapacity(self) -> int:
        return self.capacity #simply returns the set capacity

    """                                                                                         
    __init_ is a built in python function that python looks for when you call the class like for example:

    # the test case is just data: a list of strings and numbers
    test = ["Array", 1, "getSize", "getCapacity"]

    obj = DynamicArray(1)             # sees "Array", 1 -> creates the object, records null
    outputs = [None]

    outputs.append(obj.getSize())     # sees "getSize" -> calls it, records 0
    outputs.append(obj.getCapacity()) # sees "getCapacity" -> calls it, records 1

    print(outputs)                    # [None, 0, 1]

    """

    def get(self, i: int) -> int:
        return self.arr[i] #returns integer at index i assuming i index is valid

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n #sets the element i to n integer value

    def pushback(self, n: int) -> None:
        if self.capacity == self.length: # so if its full when the capacity is the same as length
            self.resize() # then resize
        self.arr[self.length] = n #now add n at the end of the array
        self.length += 1 #updating the size
  
    def popback(self) -> int:
        last = self.arr[self.length - 1] #capturibng the last element
        self.length -= 1 #updating the size
        return last #returns the last element 

    """
    # arr = [5, 8, 3, 9]   real elements: 5, 8, 3, 9 (full: length: 4 capacity:4)
    a.popback()            # returns 9
    # arr = [5, 8, 3, 9]   real elements: 5, 8, 3 (9 is junk but still there, length: 3 capacity: 4)
    a.pushback(7)          # writes to arr[length] = arr[3]
    # arr = [5, 8, 3, 7]   real elements: 5, 8, 3, 7 (full again! 9 is replaced length/capacity: 4)
    """

    def resize(self) -> None:
        newCap = self.capacity * 2 #double capacity
        oldArr = self.arr #capture old Arr before modifying
        self.arr = [0] * newCap # resetting array with new capacity
        self.capacity = newCap #setting new capacity as well
        for i in range(self.length): #length never changes!
            self.arr[i] = oldArr[i] #copying old array values into new one

    # arr = [5, 8, 3, 9], length 2, capacity 4    (3 and 9 are popped leftovers)
    # resize() called directly:
    #   range(self.length)  copies 5, 8        -> [5, 8, 0, 0, 0, 0, 0, 0]
    #   range(len(oldArr))  copies 5, 8, 3, 9  -> [5, 8, 3, 9, 0, 0, 0, 0]

    """
    Testing 
    a = DynamicArray(1)
    print(a.getSize())       # 0
    print(a.getCapacity())   # 1
    print(a.pushback(1))     # None  (this is the "null")
    print(a.arr)             # [1]

    a real test of whats going on
    """
