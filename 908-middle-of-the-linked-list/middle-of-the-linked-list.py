# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        c=0
        temp=head
        while temp!=None:
            c=c+1
            temp=temp.next
        p=c//2
        temp=head
        for i in range(p) :
            temp=temp.next
        return temp