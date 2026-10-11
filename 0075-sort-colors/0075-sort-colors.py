
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Sort the array in-place without returning anything.
        0 represents red, 1 represents white, and 2 represents blue.
        """

        # l: Boundary for the next 0
        # mid: Current element being examined
        # r: Boundary for the next 2
        l = 0
        mid = 0
        r = len(nums) - 1

        # Continue until all elements have been processed
        while mid <= r:

            # Case 1: Current element is 0
            if nums[mid] == 0:
                # Move 0 to the left partition
                nums[l], nums[mid] = nums[mid], nums[l]

                # Both positions are now correctly processed
                l += 1
                mid += 1

            # Case 2: Current element is 1
            elif nums[mid] == 1:
                # 1 belongs in the middle partition
                mid += 1

            # Case 3: Current element is 2
            else:
                # Move 2 to the right partition
                nums[r], nums[mid] = nums[mid], nums[r]

                # The rightmost position is now processed
                r -= 1

                # Do NOT increment mid here:
                # The swapped-in element has not been examined yet.
