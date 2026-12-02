class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        for item in strs:
            current_freq = [0 for i in range(26)]
            for char in item:
                current_freq[ord(char) - ord('a')] += 1
            str_freq = str(current_freq)
            if str_freq in freq: freq[str_freq].append(item)
            else: freq[str_freq] = [item]
        return list(freq.values())