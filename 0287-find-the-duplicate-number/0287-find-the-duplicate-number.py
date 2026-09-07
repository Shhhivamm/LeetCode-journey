class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        # Hare & Tortise Algorithm

        slow = nums[0]
        fast = nums[0]

        # Move slow once and fast twice
        # to start detecting the cycle
        slow = nums[slow]
        fast = nums[nums[fast]]

        # 1st phase: Detect the cycle
        while slow != fast:
            slow = nums[slow]          # Move slow by 1 step
            fast = nums[nums[fast]]    # Move fast by 2 steps

        # 2nd phase: Find the entrance of the cycle
        # Reset slow to the starting point
        slow = nums[0]

        while slow != fast:
            slow = nums[slow]          # Move both one step
            fast = nums[fast]

        # slow and fast meet at the cycle entrance,
        # which represents the duplicate number
        return slow