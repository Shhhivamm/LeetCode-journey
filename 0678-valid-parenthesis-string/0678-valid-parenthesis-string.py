class Solution:
    def checkValidString(self, s: str) -> bool:
        # stack1 stores the indexes of '('
        stack1 = []

        # stack2 stores the indexes of '*'
        # '*' can later be treated as '(' or ')' or empty
        stack2 = []

        for i in range(len(s)):

            if s[i] == "(":
                # Store the index of the opening parenthesis
                stack1.append(i)

            elif s[i] == "*":
                # Store the index of '*'
                # It can potentially be used to balance '(' or ')'
                stack2.append(i)

            else:  # s[i] == ')'

                # First try to match ')' with an actual '('
                if stack1:
                    stack1.pop()

                # If there is no '(' available,
                # use '*' as an opening parenthesis.
                elif stack2:
                    stack2.pop()

                # No '(' or '*' available to match ')'
                else:
                    return False

        # At this point, there may still be unmatched '('.
        # We can use '*' as ')' to close them.
        while stack1 and stack2:

            # The '*' must appear AFTER the '('.
            # Example: "(*" -> valid because '(' comes before '*'.
            if len(stack1) > len(stack2):
                return False

            if stack1.pop() > stack2.pop():
                # '*' occurs before '('.
                # Therefore, '*' cannot act as ')' for this '('.
                return False

        # If there are still '(' left, there aren't enough '*'
        # characters to close them.
        return len(stack1) == 0