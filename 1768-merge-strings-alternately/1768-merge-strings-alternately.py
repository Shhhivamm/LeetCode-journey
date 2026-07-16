class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = len(word1)
        m = len(word2)
        ans = ''
        while n>0 and m>0:
            ans += word1[len(word1) - n]
            ans += word2[len(word2) - m]
            n -= 1
            m -= 1
        # These loops runs when word1 size and word2 size are different
        while n > 0:
            ans += word1[len(word1) - n]
            n -= 1
        while m > 0:
            ans += word2[len(word2) - m]
            m -= 1
        return ans
