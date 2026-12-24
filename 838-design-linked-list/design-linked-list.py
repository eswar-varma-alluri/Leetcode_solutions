class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class MyLinkedList(object):

    def __init__(self):
        self.head=None

    def get(self, index):
        c=0
        temp=self.head
        while temp!=None:
            if c==index:
                return temp.data
            c=c+1
            temp=temp.next
        return -1
        

    def addAtHead(self, val):
        newnode=Node(val)
        newnode.next=self.head
        self.head=newnode

    def addAtTail(self, val):
        """
        :type val: int
        :rtype: None
        """
        newnode=Node(val)
        newnode.next=None
        if self.head==None:
            self.head=newnode
            return
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=newnode

    def addAtIndex(self, index, val):
        """
        :type index: int
        :type val: int
        :rtype: None
        """
        newnode=Node(val)
        if index<0:
            print("Invalid Index")
            return
        if index==0:
            self.addAtHead(val)
            return
        temp=self.head
        for i in range(index-1):
            if temp==None:
                print("invalid position")
                return
            temp=temp.next
        if temp==None:
            return
        newnode.next=temp.next
        temp.next=newnode

    def deleteAtIndex(self, index):
        """
        :type index: int
        :rtype: None
        """
        if index<0 or self.head==None:
            print("Invalid Index")
            return
        if index==0:
            self.head=self.head.next
            return
        temp=self.head
        for i in range(index-1):
            if temp==None: return
            temp=temp.next
        if temp!=None and temp.next!=None: temp.next=temp.next.next
        
        




# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)