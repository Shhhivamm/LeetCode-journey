class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word:
            return word
        
        stack = []
        res = ""
        i = 0
        while word[i] != ch:
            stack.append(word[i])
            i+= 1
        stack.append(word[i])
        i += 1
        while stack:
            res += stack.pop()
        ans = res + word[i:]
        return ans
