class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m = len(matrix)       # Number of rows
        n = len(matrix[0])    # Number of columns

        # Treat the 2D matrix like a sorted 1D array
        # Total elements = m * n
        l = 0
        r = m * n - 1

        while l <= r:

            # Find the middle index
            mid = (l + r) // 2

            # Convert 1D index to 2D matrix coordinates
            # Row = mid // n
            # Column = mid % n
            row = mid // n
            col = mid % n

            # Target is smaller, search left half
            if matrix[row][col] > target:
                r = mid - 1

            # Target is larger, search right half
            elif matrix[row][col] < target:
                l = mid + 1

            # Target found
            else:
                return True

        # Target does not exist in the matrix
        return False