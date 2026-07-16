class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1] == ch: #Check the stack is empty and if not checks the top of stack is not equal to current character
                stack.pop()
            else:
                stack.append(ch)
        return ''.join(stack)
