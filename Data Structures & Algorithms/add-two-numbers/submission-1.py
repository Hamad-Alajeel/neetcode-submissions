# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carried = 0
        dummy = ListNode()
        cur = dummy
        while l1 or l2:
            if l1 and l2:
                res = l1.val + l2.val + carried
                carried = res//10
                kept = res%10
                cur.next = ListNode(kept)
                cur = cur.next
                l1 = l1.next
                l2 = l2.next
            elif l1:
                res = l1.val + carried
                carried = res//10
                kept = res%10
                cur.next = ListNode(kept)
                cur = cur.next
                l1 = l1.next
            elif l2:
                res = l2.val + carried
                carried = res//10
                kept = res%10
                cur.next = ListNode(kept)
                cur = cur.next
                l2 = l2.next
        if carried > 0:
            kept = carried
            carried = 0
            cur.next = ListNode(kept)
            cur = cur.next

        return dummy.next

            
