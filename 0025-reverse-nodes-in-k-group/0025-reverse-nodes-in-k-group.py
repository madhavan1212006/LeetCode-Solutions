# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverlist(l1,stop):
            
            prev=stop
            curr=l1
            while curr!=stop:
                newNode=curr.next
                curr.next=prev
                prev=curr
                curr=newNode
            return prev
        dummy=ListNode(0)
        prevs=dummy
        prevs.next=head
        while True:
            kth=prevs
            for i in range(k):
                kth=kth.next
                if kth is None:
                    return dummy.next
            startgrp=prevs.next
            stop=kth.next
            newhead=reverlist(startgrp,stop)

            prevs.next=newhead
            prevs=startgrp
        return dummy.next


        
            
        
            



        