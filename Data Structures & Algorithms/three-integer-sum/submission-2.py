class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        for index in range(len(nums)):
            if index > 0 and nums[index] == nums[index-1]: continue
            if nums[index] > 0: break
            left, right = index + 1, len(nums) - 1
            while left < right: 
                total = nums[index] + nums[left] + nums[right]                
                if total > 0: right -= 1
                elif total < 0: left += 1
                else: 
                    ans.append([nums[index], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left + 1]: left += 1
                    while left < right and nums[right] == nums[right - 1]: right -= 1
                    left += 1
                    right -= 1
        return ans
            
