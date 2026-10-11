
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        
        n = len(nums)

        # Step 1: Find the pivot from right to left
        # Stop when nums[idx] < nums[idx + 1]
        idx = n - 2

        while idx >= 0 and nums[idx] >= nums[idx + 1]:
            idx -= 1

        # Step 2: If a pivot exists, find its successor
        if idx >= 0:
            j = n - 1

            # Find the rightmost element greater than the pivot
            while nums[j] <= nums[idx]:
                j -= 1

            # Step 3: Swap the pivot with its successor
            nums[idx], nums[j] = nums[j], nums[idx]

        # Step 4: Reverse the suffix after the pivot
        # The suffix is in descending order, so reversing it
        # produces the smallest possible ascending arrangement
        l, r = idx + 1, n - 1

        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
"""
        Algorithm: Next Permutation (Greedy + Two Pointers)

        1. Find the pivot:
           Traverse from right to left to find the first index `idx`
           where nums[idx] < nums[idx + 1].

        2. Find the successor:
           If a pivot exists, traverse from the right to find the first
           element greater than nums[idx].

        3. Swap:
           Swap the pivot with its successor to create a slightly
           larger permutation.

        4. Reverse the suffix:
           Reverse all elements after the pivot to arrange them in
           ascending order, producing the smallest possible permutation
           greater than the original one.

        5. If no pivot exists:
           The array is in descending order, meaning it is the last
           permutation. Reversing the entire array gives the first
           permutation in ascending order.

        Time Complexity: O(n)
        Auxiliary Space: O(1)
        """
