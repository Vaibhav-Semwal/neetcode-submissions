import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_rate, max_rate = 1, max(piles)
        ans = max_rate
        while min_rate <= max_rate: 
            middle = (min_rate + max_rate) // 2
            curr_h = 0
            for banana in piles: 
                curr_h += math.ceil(banana/middle)

            if curr_h <= h:
                if ans > middle: ans = middle
                max_rate = middle - 1
            else: min_rate = middle + 1
        return ans
        