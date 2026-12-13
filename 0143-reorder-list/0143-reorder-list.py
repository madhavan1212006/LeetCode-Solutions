# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        prev=None
        curr=slow.next
        slow.next=None
               
        while curr:
            newnode=curr.next
            curr.next=prev
            prev=curr
            curr=newnode
        first=head
        secound=prev
        while secound:
            t1=first.next
            t2=secound.next
            first.next=secound
            secound.next=t1
            first=t1
            secound=t2
        
        


        
        
        