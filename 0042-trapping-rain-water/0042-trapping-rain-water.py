class Solution:
    def trap(self, height: list[int]) -> int:
        
        left=0
        right=len(height)-1

        leftmax=0
        rightmax=0
        totalwater =0

        while left<right:
            leftmax=max(leftmax,height[left])
            rightmax=max(rightmax,height[right])

            if leftmax<=rightmax:

                totalwater+=leftmax-height[left]
                left+=1

            else:
                totalwater+=rightmax-height[right] 
                right-=1

        return totalwater