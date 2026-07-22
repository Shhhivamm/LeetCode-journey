class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        countS = [0] *26
        countT = [0] *26

        for ch in s:
            countS[ord(ch) -97] += 1
        
        for ch in target:
            countT[ord(ch) -97] += 1
        ans = []
        
        for ch in set(target):
            idx = ord(ch) -97
            ans.append(countS[idx] // countT[idx])
        return min(ans)
        