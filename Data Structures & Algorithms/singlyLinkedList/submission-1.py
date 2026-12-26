#defining the node
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next 

"""
a = ListNode(1)    # a.next is None
b = ListNode(2)    # b.next is None

a.next = b         # now a points to b
"""

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(0) #set head to random number 
        self.tail = self.head #tail is the same as head
    
    def get(self, index: int) -> int:
        curr = self.head.next #can't be head because that placeholder value
        i = 0 # for tracking index
        while curr != None: #iterate through linkedlist until its done
            if i == index: #if i is equal to index
                return curr.val #then return current value
            i += 1 #increment index
            curr = curr.next #go to the next item on list
        return -1 #otherwise out of bounds return -1

    def insertHead(self, val: int) -> None:
        newNode = ListNode(val) #create a new node
        newNode.next = self.head.next #set the new node to the old head
        self.head.next = newNode #now set the old head to the new node to complete the loop
        if newNode.next is None: #checking if list is empty
            self.tail = newNode #then set the tail to the new head

    def insertTail(self, val: int) -> None:
        newNode = ListNode(val) #creating new node
        self.tail.next = newNode #pointing the tail to the new node
        self.tail = newNode #setting the tail as the new node

    def remove(self, index: int) -> bool:
        curr = self.head #set to dummy head because we are tracking what comes next
        i = 0 #used to track index like in get()
        while curr.next != None: #loop through list
            if i == index: #if i matches index
                if curr.next == self.tail: #in case index happens to land on tail
                    self.tail = curr #then set tail to current
                curr.next = curr.next.next #remove the connection by pointing the node after it
                return True #exit success
            i += 1 #increment index
            curr = curr.next #move onto next node
        return False #exit failiure index out of bounds

    def getValues(self) -> List[int]:
        curr = self.head.next #initialized to head next to dummy node
        arr = [] #empty array declared
        while curr != None: #iterate through list
            arr.append(curr.val) #add values in order to array
            curr = curr.next #go to next node
        return arr #return array


        
