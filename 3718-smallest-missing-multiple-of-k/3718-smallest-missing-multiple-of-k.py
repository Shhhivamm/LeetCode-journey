class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        hashset = set()

        for num in nums:
            if num % k == 0:
                hashset.add(num)
        for i in range(k,max(nums) + k, k ):
            if i not in hashset:
                return i
        return i + k

