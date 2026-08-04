class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:

        # Dictionary to store the frequency of each number
        mapp = {}

        # Count how many times each number appears
        for num in nums:
            if num in mapp:
                mapp[num] += 1
            else:
                mapp[num] = 1

        # List to store [number, frequency] pairs
        num_list = []

        # Convert dictionary into a list of pairs
        # Example:
        # {1:2, 2:3, 3:1}
        # becomes
        # [[1,2], [2,3], [3,1]]
        for key, value in mapp.items():
            num_list.append([key, value])

        # Sort according to:
        # 1. Frequency in ascending order
        # 2. If frequencies are equal, number in descending order
        num_list.sort(key=lambda x: (x[1], -x[0]))

        # Store the final sorted array
        ans = []

        # Repeat each number according to its frequency
        # Example:
        # [3,1] -> append 3 once
        # [1,2] -> append 1 twice
        for num, freq in num_list:
            for _ in range(freq):
                ans.append(num)

        return ans