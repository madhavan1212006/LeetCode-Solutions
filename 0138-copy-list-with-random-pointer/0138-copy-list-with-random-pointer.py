"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        d={}
        o=head
        
        while head:
            d[head]=Node(head.val)
            head=head.next
        head=o
        
        while head:
            
            d[head].next=d[head.next] if head.next else None
            d[head].random=d[head.random] if head.random else None
            head=head.next
        return d[o]
        

        