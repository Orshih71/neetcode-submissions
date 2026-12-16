# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        start = dummy
        headStart = head
        for i in range(n):
            headStart = headStart.next

        while headStart:
            start = start.next
            headStart = headStart.next
            
        start.next = start.next.next
        return dummy.next
