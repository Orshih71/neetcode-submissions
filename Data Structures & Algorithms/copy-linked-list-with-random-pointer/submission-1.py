"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None
        nodes = {}
        dummy = head
        while dummy:
            nodes[dummy] = Node(dummy.val)
            dummy = dummy.next
        
        dummy = head
        while dummy:
            curr = nodes[dummy]
            if dummy.next:
                nextNode = nodes[dummy.next]
                curr.next = nextNode
            if dummy.random:
                randomNode = nodes[dummy.random]
                curr.random = randomNode
            dummy = dummy.next
        
        return nodes[head]

        
                