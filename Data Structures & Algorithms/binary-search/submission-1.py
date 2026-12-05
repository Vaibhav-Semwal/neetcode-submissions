class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)
        while left < right: 
            middle = (left + right) // 2
            print(left, right, middle, nums[middle])
            if nums[middle] < target: left = middle + 1
            elif nums[middle] > target: right = middle
            else: return middle
        return -1