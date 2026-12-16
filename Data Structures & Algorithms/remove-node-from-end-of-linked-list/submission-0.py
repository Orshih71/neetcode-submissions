# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        start = head
        headStart = head
        for i in range(n):
            headStart = headStart.next
        
        if not headStart:
            head = head.next
            start.next = None
            return head

        while headStart.next:
            start = start.next
            headStart = headStart.next
            
        start.next = start.next.next
        return head
