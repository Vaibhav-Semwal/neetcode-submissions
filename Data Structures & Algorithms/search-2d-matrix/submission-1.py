class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix: 
            if row[0] <= target and row[-1] >= target : 
                return self.binarySearch(row,target,0,len(row)) != -1
        return False

    def binarySearch(self, arr: list[int], target:int, left:int, right:int):
        if left > right:
            return -1

        mid = left + (right - left) // 2

        if arr[mid] == target: return mid
        elif arr[mid] < target: return self.binarySearch(arr, target, mid + 1, right)
        else: return self.binarySearch(arr, target, left, mid - 1)