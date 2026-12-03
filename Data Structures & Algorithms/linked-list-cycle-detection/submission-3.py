# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return False

        cur = head
        fast = head

        while cur and fast and fast.next:
            cur = cur.next
            fast = fast.next.next

            if cur == fast:
                return True

        return False