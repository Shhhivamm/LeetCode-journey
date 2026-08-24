class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        even_vals = sorted(nums[0::2])              # ascending
        odd_vals = sorted(nums[1::2], reverse=True)  # descending

        result = [0] * len(nums)
        result[0::2] = even_vals
        result[1::2] = odd_vals

        return result