# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []
        temp = head
        while temp:
            arr.append(temp.val)
            temp = temp.next
        left, right = 0, len(arr) - 1
        ans = head
        print(arr)
        while left <= right: 
            if left == right: 
                head.val = arr[left]
                break
            head.val , head.next.val = arr[left], arr[right]
            head = head.next.next
            left, right = left + 1, right - 1 