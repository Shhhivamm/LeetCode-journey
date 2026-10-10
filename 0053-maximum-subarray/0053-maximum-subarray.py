class Solution(object):
    def maxSubArray(self, nums):
        maxi = nums[0]   # Stores the maximum subarray sum found so far
        total = 0        # Stores the sum of the current subarray

        for i in range(len(nums)):
            total += nums[i]   # Add current element to current subarray

            # Update maximum if current subarray has a larger sum
            maxi = max(maxi, total)

            # If sum becomes negative, start a new subarray
            # because a negative sum will reduce the future sum
            if total < 0:
                total = 0

        return maxi