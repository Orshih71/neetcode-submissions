# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next:
            return
        slow = head
        fast = head
        prev = None
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = None

        l2 = self.reverse(slow)
        self.merge(head, l2)


    def reverse(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        node = self.reverse(head.next)
        head.next.next = head
        head.next = None
        return node

    def merge(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        flag = False
        res = node = ListNode()
        while l1 and l2:
            print(node.val)
            if flag:
                node.next = l2
                l2 = l2.next
                flag = False
            else:
                node.next = l1
                l1 = l1.next
                flag = True
            node = node.next
        
        node.next = l1 or l2
        return res.next
