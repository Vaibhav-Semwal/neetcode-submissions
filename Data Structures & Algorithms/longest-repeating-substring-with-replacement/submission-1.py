class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        ans = 0

        for right in range(len(s)):
            count[s[right]] = 1 + count.get(s[right], 0)
            if max_freq < count[s[right]]: 
                max_freq = count[s[right]]
            if (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1
            if ans < right - left + 1:
                ans = right - left + 1
        return ans