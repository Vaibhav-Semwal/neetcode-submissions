class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        hashmap = {}
        for item in s: 
            hashmap[item] = hashmap[item] + 1 if item in hashmap else 1
        for item in t: 
            if item not in hashmap: return False
            hashmap[item] -= 1
        
        return all(item == 0 for item in hashmap.values())