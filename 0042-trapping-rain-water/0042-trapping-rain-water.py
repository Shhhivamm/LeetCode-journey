class Solution:
    def trap(self, height: List[int]) -> int:
        left=0
        right=len(height)-1

        leftmax=0
        rightmax=0
        totalwater =0

        while left<right:
            leftmax=max(leftmax,height[left])
            rightmax=max(rightmax,height[right])

            if leftmax<rightmax:

                totalwater+=leftmax-height[left]
                left+=1

            else:
                totalwater+=rightmax-height[right] 
                right-=1

        return totalwater               

#         n = len(height)
#         leftmax = [0] * n
#         rightmax = [0] * n

#         #creating a leftmax list which keep track of the left max element 
#         leftmax[0] = height[0]
#         for i in range(1,n):
#             leftmax[i] = max(leftmax[i-1], height[i])

#         #creating a rightmax list which keep track of the right max element 
#         rightmax[n-1] = height[n-1]
#         for i in range(n-2,-1,-1):
#             rightmax[i] = max(rightmax[i+1], height[i])

#         #now we will calculate the water trapped between these left and right walls of each i-index
#         tappedWater = 0
#         for i in range(n):
#             h = min(leftmax[i], rightmax[i]) - height[i]
#             tappedWater += h
#         return tappedWater      
# __import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

     


