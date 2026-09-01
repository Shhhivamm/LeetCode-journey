class Solution(object):
# Brute force : TC: o((n+m)(n*m)) + o(n*m)
    # def markinf(self, matrix, row, col):
    #     """
    #     Given a cell (row, col) that contains a 0, mark every OTHER
    #     non-zero cell in its row and column as float('inf').
    #     We use 'inf' instead of 0 as a temporary marker so that we can
    #     later tell 'originally zero' apart from 'zeroed out by us'.
    #     """
    #     r = len(matrix)      # number of rows
    #     c = len(matrix[0])   # number of columns

    #     # Walk down the column `col`, marking non-zero cells as inf
    #     for i in range(0, r):
    #         if matrix[i][col] != 0:
    #             matrix[i][col] = float("inf")

    #     # Walk across the row `row`, marking non-zero cells as inf
    #     for j in range(0, c):
    #         if matrix[row][j] != 0:
    #             matrix[row][j] = float("inf")

    # def setZeroes(self, matrix):
    #     """
    #     Sets entire row and column to 0 for every cell that is originally 0.
    #     Uses float('inf') as a temporary sentinel to avoid cascading:
    #     since we only call markinf() on cells that are still 0 at the time
    #     we visit them, cells we've already turned into 'inf' won't
    #     accidentally trigger another markinf() call.
    #     """
    #     r = len(matrix)
    #     c = len(matrix[0])

    #     # Pass 1: find every original zero and mark its row/column as inf
    #     for i in range(0, r):
    #         for j in range(0, c):
    #             if matrix[i][j] == 0:
    #                 self.markinf(matrix, i, j)

    #     # Pass 2: convert all inf markers into actual zeroes
    #     for i in range(0, r):
    #         for j in range(0, c):
    #             if matrix[i][j] == float("inf"):
    #                 matrix[i][j] = 0

# # Better solution 
    def setZeroes(self, matrix):
        r = len(matrix)
        c = len(matrix[0])

        # rowtrack[i] = -1 means row i contains at least one zero
        # coltrack[j] = -1 means column j contains at least one zero
        rowtrack = [0] * r
        coltrack = [0] * c

        # Pass 1: scan the whole matrix once and record which rows/cols
        # need to be zeroed out, without mutating matrix yet
        for i in range(0, r):
            for j in range(0, c):
                if matrix[i][j] == 0:
                    rowtrack[i] = -1
                    coltrack[j] = -1

        # Pass 2: zero out every cell that lies in a flagged row or column
        for i in range(0, r):
            for j in range(0, c):
                if rowtrack[i] == -1 or coltrack[j] == -1:
                    matrix[i][j] = 0