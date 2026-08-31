class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        for i in range(n):
            if nums[i]%2 == 0:
                nums[i] = 0
            else:
                nums[i] = 1
        # Counts subarrays with sum <= goal
        def counter(nums, k):
            if k < 0:
                return 0

            l, r = 0, 0
            total, res = 0, 0

            while r < n:
                total += nums[r]

                # Shrink window if sum becomes too large
                while total > k:
                    total -= nums[l]
                    l += 1

                # All subarrays ending at r are valid
                res = res + r - l + 1
                r += 1

            return res

        # exactly(k) = atMost(k) - atMost(k - 1)
        return counter(nums, k) - counter(nums, k - 1)