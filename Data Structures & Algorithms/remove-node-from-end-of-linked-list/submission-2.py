# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            length += 1
            cur = cur.next
        idx = length - n
        cur = head
        count = 0
        prev = None
        while count < idx:
            prev = cur
            cur = cur.next
            count += 1
        if prev:
            prev.next = cur.next
        elif cur == head:
            temp = cur.next
            cur.next = None
            head = temp
        return head

