class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for x in asteroids:
            if x > 0: # current element is positive add that to stack until neg appear
                stack.append(x)
            else: # current element is negative
                while stack and stack[-1] > 0 and stack[-1] < abs(x):  # stack top is positive but it is less than current element
                    stack.pop()
                if stack and stack[-1] == abs(x):  # direction is opposite but magnitude is same
                    stack.pop()
                elif not stack or stack[-1] < 0: # in case stack become empty or its top value is negative we will simply append the new negative value in stack
                    stack.append(x)
            
        return stack
            