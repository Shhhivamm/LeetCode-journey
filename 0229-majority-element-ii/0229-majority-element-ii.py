
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        n = len(nums)

        # Initialize two potential majority element candidates
        maj1 = None
        count1 = 0

        maj2 = None
        count2 = 0

        # First pass: Find potential candidates using Boyer-Moore Voting Algorithm
        for num in nums:

            # If the current number matches the first candidate, increase its count
            if num == maj1:
                count1 += 1

            # If the current number matches the second candidate, increase its count
            elif num == maj2:
                count2 += 1

            # If the first candidate's count becomes zero, replace it
            elif count1 == 0:
                maj1 = num
                count1 = 1

            # If the second candidate's count becomes zero, replace it
            elif count2 == 0:
                maj2 = num
                count2 = 1

            # If the number matches neither candidate and both counts are nonzero,
            # decrease both counts (cancel out three different elements)
            else:
                count1 -= 1
                count2 -= 1

        # Second pass: Count the actual occurrences of both candidates
        freq1 = 0
        freq2 = 0

        for num in nums:

            # Count occurrences of the first candidate
            if num == maj1:
                freq1 += 1

            # Count occurrences of the second candidate
            if num == maj2:
                freq2 += 1

        # Store the elements that appear more than n/3 times
        res = []

        # Verify whether the first candidate satisfies the majority condition
        if freq1 > n // 3:
            res.append(maj1)

        # Verify whether the second candidate satisfies the majority condition
        if freq2 > n // 3:
            res.append(maj2)

        # Return all elements that appear more than n/3 times
        return res
