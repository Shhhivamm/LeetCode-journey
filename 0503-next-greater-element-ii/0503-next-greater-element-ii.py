class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Initially assume that every element has no next greater element
        ans = [-1] * n

        # Stack stores possible next greater elements
        stack = []

        # Traverse the array twice from right to left
        # We use i % n to simulate the circular array
        for i in range(2 * n - 1, -1, -1):

            # Remove elements from stack that are smaller than
            # or equal to the current element
            while stack and stack[-1] <= nums[i % n]:
                stack.pop()

            # We only store answers during the first pass
            # (i < n means we are processing the actual indices)
            if i < n:
                if stack:
                    ans[i] = stack[-1]

            # Current element can be a next greater element
            # for elements to its left
            stack.append(nums[i % n])

        return ans