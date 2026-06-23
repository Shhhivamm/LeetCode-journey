class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        # TC - O(nlogn)
        # nums.sort()
        # return max((nums[-1] * nums[-2] * nums[-3]),(nums[0] * nums[1] * nums[-1]))

        # Easy question in TCS NQT 2026

        #without sort- keep track of min and max values
        #TC - O(n)

        min1 = min2 = 1001
        max1 = max2 = max3 = -1001
        
        for n in nums:
            if n < min1:
                min2 = min1
                min1  = n
            elif n < min2:
                min2 = n


            if n > max1:
                max3 = max2
                max2 = max1
                max1 = n
            elif n > max2:
                max3 = max2
                max2 = n
            elif n > max3:
                max3 = n
        return max(max1 * max2 * max3 , min1 * min2 * max1)

