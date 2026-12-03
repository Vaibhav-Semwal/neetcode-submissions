class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charlist = set()
        left = 0
        ans = 0
        for index in range(len(s)):
            while s[index] in charlist:
                charlist.remove(s[left])
                left += 1
            charlist.add(s[index])
            if index - left + 1 > ans: 
                ans = index - left + 1
        return ans