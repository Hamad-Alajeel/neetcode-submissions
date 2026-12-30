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
        dummy = Node(0)
        copy = dummy
        cur = head
        NodeToPos = {None: None}
        PosToNode = {None: None}
        PosToRand = {None: None}
        pos = 1
        while cur:
            copy.next = Node(cur.val)
            PosToNode[pos] = copy.next
            NodeToPos[cur] = pos
            copy = copy.next
            cur = cur.next
            pos += 1
        # Now we have mappings between Nodes to position, we can create the position to rand pointer mapping
        cur = head
        pos = 1
        copy = dummy.next
        while cur:
            PosToRand[pos] = NodeToPos[cur.random]
            copy.random = PosToNode[PosToRand[pos]]
            copy = copy.next
            pos += 1
            cur = cur.next
        # Now we have a mapping between the position of the current node we are at to the position of the node pointed at by the random pointer, so we can iterate through the copy to give it its random pointers
        # copy = dummy.next
        # pos = 1
        # while copy:
        #     copy.random = PosToNode[PosToRand[pos]]
        #     copy = copy.next
        #     pos += 1
        return dummy.next



            