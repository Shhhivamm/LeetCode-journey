class Solution:
    def smallestSubsequence(self, s: str) -> str:
        n = len(s)
        result = []

        last_idx= [0] * 26
        taken = [False] * 26

        for i in range(n):
            ch= s[i]
            last_idx[ord(ch) - 97] = i
        for i in range(n):
            idx = ord(s[i]) - 97

            if taken[idx]:
                continue
            while result and s[i] < result[-1] and last_idx[ord(result[-1]) - 97] > i:
                taken[ord(result[-1]) - 97] = False
                result.pop()
            result.append(s[i])
            taken[idx] = True
        return "".join(result)