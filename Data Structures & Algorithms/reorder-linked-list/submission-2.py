# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        stk = []
        while slow: 
            stk.append(slow)
            slow = slow.next
        ptr = head
        while stk: 
            temp = stk.pop()
            temp.next, ptr.next = ptr.next, temp
            ptr = ptr.next.next
        ptr.next = None