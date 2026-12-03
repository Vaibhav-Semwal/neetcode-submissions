class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        min_index = 0
        max_index = len(numbers) - 1
        while max_index > min_index :
            res = numbers[max_index] + numbers[min_index]
            if res < target: min_index += 1
            elif res > target: max_index -= 1
            else: return [min_index + 1, max_index + 1]
        return [-1,-1]
