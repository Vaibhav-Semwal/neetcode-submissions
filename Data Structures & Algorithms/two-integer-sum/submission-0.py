class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        answer = []
        for index in range(len(nums)): 
            if nums[index] in seen : 
                answer.append(seen[nums[index]])
                answer.append(index)
            else: 
                seen[target - nums[index]] = index
        return answer