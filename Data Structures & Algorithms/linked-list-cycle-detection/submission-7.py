# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        if head == None:
            return False
        if head.next:
            slow = head.next
        else:
            return False
        if head.next.next:
            fast = head.next.next
        else:
            return False
        while (head.next or head.next.next):
            if slow == fast:
                return True
            if slow.next:
                slow = slow.next
            else:
                return False
            if fast.next != None and fast.next.next != None:
                fast = fast.next.next
            else:
                return False
        return False
