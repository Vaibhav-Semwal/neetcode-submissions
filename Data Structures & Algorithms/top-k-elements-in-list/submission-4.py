class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [ [] for i in range(len(nums) + 1)]
        for item in nums: 
            count[item] = 1 + count.get(item, 0)
        for item in count: 
            freq[count[item]].append(item)
        answer = []
        for list_item in freq[::-1]: 
            for item in list_item: 
                answer.append(item)
                if len(answer) == k: return answer
        return answer
