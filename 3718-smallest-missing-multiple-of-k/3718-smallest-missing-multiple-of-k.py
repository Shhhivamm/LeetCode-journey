class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        nums.sort()
        
        for i in range(k, max(nums) + k, k):
            if i not in nums:
                return i 
        return i + k
