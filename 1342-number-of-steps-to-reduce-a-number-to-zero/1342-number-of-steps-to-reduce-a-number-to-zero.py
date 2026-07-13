class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0 
        while num:
            if num%2 ==0:
                num //= 2 #divide if number if even
            else:
                num -= 1 #subtract 1 if number is odd
            steps += 1
        return steps