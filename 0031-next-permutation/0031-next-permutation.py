class Solution(object):
    def nextPermutation(self, nums):
        n = len(nums)

        idx = -1

        # Find the first decreasing element from the right
        for i in range(n - 1, 0, -1):
            if nums[i - 1] < nums[i]:
                idx = i - 1
                break

        # If a valid index exists, find the smallest
        # element greater than nums[idx] from the right
        if idx != -1:
            for j in range(n - 1, idx, -1):
                if nums[j] > nums[idx]:
                    swap_idx = j
                    break

            # Swap
            nums[idx], nums[swap_idx] = nums[swap_idx], nums[idx]

        # Reverse the part after idx
        nums[idx + 1:] = reversed(nums[idx + 1:])