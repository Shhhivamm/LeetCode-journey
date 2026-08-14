class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for ch in s:

            # If opening bracket is found,
            # append it to the stack
            if ch == '(' or ch == '{' or ch == '[':
                stack.append(ch)

            else:
                # If stack is empty, there is no opening
                # bracket available to match this closing bracket
                if len(stack) == 0:
                    return False

                # Remove the most recent opening bracket
                # and store it for comparison
                popped = stack.pop()

                # Check whether the popped opening bracket
                # matches the current closing bracket
                if (ch == ')' and popped == '(') or \
                   (ch == ']' and popped == '[') or \
                   (ch == '}' and popped == '{'):
                    continue

                else:
                    # Brackets don't match
                    return False

        # Stack must be empty.
        # If anything remains, there are unmatched opening brackets.
        return len(stack) == 0