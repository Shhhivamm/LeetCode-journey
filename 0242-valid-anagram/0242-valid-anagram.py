class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0] * 26

        for ch in s:
            idx = ord(ch) - 97
            count[idx] += 1
        
        for ch in t:
            idx = ord(ch) - 97
            count[idx] -= 1
        
        for num in count:
            if num < 0:
                return False
        return True