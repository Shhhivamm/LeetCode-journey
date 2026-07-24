class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        i = 0
        j = n - 1
        k = n - 1
        while i <= j:
            if nums[i]**2 < nums[j]**2:
                res[k] = nums[j]**2
                k -= 1 
                j -= 1
            else:
                res[k] = nums[i]**2
                k -= 1
                i += 1
        return res