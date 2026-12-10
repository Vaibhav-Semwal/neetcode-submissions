# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        temp = head
        visited = set()
        while temp: 
            print(temp, temp.val)
            if temp in visited: return True
            visited.add(temp)
            temp = temp.next
        return False