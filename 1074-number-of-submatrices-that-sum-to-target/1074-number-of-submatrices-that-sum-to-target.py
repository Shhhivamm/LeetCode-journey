
class Solution:
    def numSubmatrixSumTarget(self, matrix: list[list[int]], target: int) -> int:
        """
        Algorithm: Prefix Sum + Hash Map

        1. Calculate row-wise prefix sums:
           Each matrix[row][col] stores the sum of elements from
           column 0 to col in that row.

        2. Fix the starting column (start) and ending column (j)
           to define a range of columns.

        3. For each row, calculate the sum of elements between
           start and j using prefix sums:
           row_sum = matrix[row][j] -
                     matrix[row][start - 1] if start > 0.

        4. Accumulate row_sum into cumSum to get the running sum
           of the selected columns across consecutive rows.

        5. Use a hash map to count prefix sums:
           - Initialize mapp = {0: 1}.
           - If cumSum - target exists in mapp, add its frequency
             to result.
           - Record the current cumSum in mapp.

        6. Repeat for every possible pair of columns.

        7. Return result, the total number of submatrices
           whose sum equals target.

        Time Complexity: O(rows * cols^2)
        Space Complexity: O(rows) auxiliary space.
        """

        rows = len(matrix)
        cols = len(matrix[0])

        # Step 1: Build row-wise prefix sums
        for row in range(rows):
            for col in range(1, cols):
                matrix[row][col] += matrix[row][col - 1]

        result = 0

        # Step 2: Choose the starting column
        for start in range(cols):

            # Choose the ending column
            for j in range(start, cols):

                # Store prefix sums and their frequencies
                mapp = {0: 1}
                cumSum = 0

                # Step 3: Traverse rows to find target-sum submatrices
                for row in range(rows):

                    # Calculate the sum between columns start and j
                    row_sum = matrix[row][j] - (
                        matrix[row][start - 1] if start > 0 else 0
                    )

                    # Extend the cumulative sum across rows
                    cumSum += row_sum

                    # Count previous prefix sums that produce target
                    need = cumSum - target
                    if need in mapp:
                        result += mapp[need]

                    # Record the current prefix sum frequency
                    mapp[cumSum] = mapp.get(cumSum, 0) + 1

        # Return the total number of valid submatrices
        return result
