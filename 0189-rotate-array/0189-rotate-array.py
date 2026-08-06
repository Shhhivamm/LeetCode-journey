class Solution:  
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k %= n  # to reduce the comptation
        if n == 1 or k == 0:
            return nums
        
        # Step 1: Rotate the entire array
        nums.reverse()

        # Step 2: Now reverse from 0 to k-1
        l, r = 0, k-1
        while l <= r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
        # Step 3: Now reverse from k to n-1
        l, r = k, n-1
        while l <= r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1