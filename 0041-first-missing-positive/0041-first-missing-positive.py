class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        
        # this causes TLE TC - O(n^2)
        # for i in range(1,n+2):
        #     if i not in nums:
        #         return i

        for i in range(n): # this checks the correct position for each index
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                correct_idx = nums[i] - 1
                nums[correct_idx] , nums[i] = nums[i] , nums[correct_idx]
        
        #this pass check the missing smallest positive intgere that is not present in its correct position
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1