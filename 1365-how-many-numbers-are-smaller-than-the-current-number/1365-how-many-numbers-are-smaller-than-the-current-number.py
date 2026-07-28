class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        # Brute force 
        n = len(nums)
        # ans = []
        # for i in range(n):
        #     count = 0
        #     for j in range(n):
        #         if nums[j] < nums[i]:
        #             count += 1
        #     ans.append(count)
        # return ans

        # optimal solution
        bucket = [0] * (max(nums) + 1)

        # Frequency count
        for num in nums:
            bucket[num] += 1

        # Prefix sum
        for i in range(1, len(bucket)):
            bucket[i] += bucket[i - 1]

        ans = []

        for num in nums:
            if num == 0:
                ans.append(0)
            else:
                ans.append(bucket[num - 1])

        return ans