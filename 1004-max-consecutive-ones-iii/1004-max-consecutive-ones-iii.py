class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        # Brute force TC = O(n^2) causing TLE
        # maxi , n = 0, len(nums)
        # for i in range(n):
        #     zeros = 0
        #     for j in range(i,n):
        #         if nums[j] == 0:
        #             zeros += 1
        #         if zeros > k:
        #             break
        #         maxi = max(maxi, j - i + 1)
        # return maxi


# Better solution - Sliding window
        maxi , n = 0, len(nums)
        l, r = 0, 0
        zeros = 0
        while r < n:
            if nums[r] == 0:
                zeros += 1  #keeps track of number of zeros in the window
            while zeros > k: # Checks if the zero count is more than k 
                if nums[l] == 0:# shrinks the window from left 
                                #if encountered with 0 decrease the value of zeros
                    zeros -= 1
                l += 1
            maxi = max(maxi, r - l + 1) # Finds the maximum size of window
            r += 1
        return maxi