class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Use each value as an index and negate the element at that index
        # to mark it as "seen". abs() handles values already negated.
        for i in range(n):
            idx = abs(nums[i]) - 1  # convert value to 0-based index
            if nums[idx] > 0:
                nums[idx] *= -1

        # Any index still positive was never marked → its number is missing
        res = []
        for i in range(n):
            if nums[i] > 0:
                res.append(i + 1)  # convert 0-based index back to 1-based value

        return res