class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charlist = set()
        right = 0
        ans = 0
        for index in range(len(s)):
            while s[index] in charlist:
                charlist.remove(s[right])
                right += 1
            charlist.add(s[index])
            if index - right + 1 > ans: 
                ans = index - right + 1
        return ans