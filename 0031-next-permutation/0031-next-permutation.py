
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Algorithm: Next Permutation

        1. Find the pivot:
           Traverse from right to left and find the first index idx
           where nums[idx] < nums[idx + 1].

        2. Find the successor:
           If a pivot exists, traverse from the right and find the
           first element greater than nums[idx].

        3. Swap:
           Swap the pivot with its successor to increase the
           permutation by the smallest possible amount.

        4. Reverse the suffix:
           Reverse all elements after the pivot to arrange them
           in ascending order, producing the next smallest permutation.

        5. If no pivot exists, the array is in descending order.
           Reversing the entire array produces the smallest permutation.

        Time Complexity: O(n)
        Auxiliary Space: O(1), excluding the temporary space used by
        reversed slicing in Python.
        """

        n = len(nums)
        idx = -1  # Stores the pivot index

        # Step 1: Find the first decreasing element from the right
        for i in range(n - 1, 0, -1):
            if nums[i - 1] < nums[i]:
                idx = i - 1
                break

        # Step 2: If a pivot exists, find its successor and swap
        if idx != -1:
            # Search from the right for the smallest element
            # greater than nums[idx]
            swap_idx = idx

            for j in range(n - 1, idx, -1):
                if nums[j] > nums[idx]:
                    swap_idx = j
                    break

            # Step 3: Swap the pivot with its successor
            nums[idx], nums[swap_idx] = nums[swap_idx], nums[idx]

        # Step 4: Reverse the suffix to get its smallest arrangement
        # If idx == -1, this reverses the entire array
        nums[idx + 1:] = reversed(nums[idx + 1:])
