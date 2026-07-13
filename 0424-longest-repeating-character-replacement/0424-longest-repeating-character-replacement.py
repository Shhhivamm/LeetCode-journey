class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        count = {}
        l = 0 
        maxf = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)  #Adds the new character s[r] into the window's frequency map. count.get(s[r], 0) safely returns 0 if s[r] hasn't been seen yet, avoiding a KeyError
            maxf = max(maxf,count[s[r]])
            while (r-l +1) - maxf > k: #check the validity of the window size
                count[s[l]] -= 1 #shrink the window and decrease the value of s[l] by 1
                l += 1
            res = max(res, r - l + 1) 
        return res
