class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = [] 

        # Initalize the pointers top, left, right, bottom 
        top, left = 0, 0     
        bottom, right = len(matrix) - 1, len(matrix[0]) -1
        
        # Traverse the matrix in spiral order
        while top <= bottom and left <= right: # This loop will run until the matrix collapse
            # Move left to right across the top row
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            # Moving top to bottom across right column
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1
            # Moving right to left across bottom row (if it is still valid)
            if top <= bottom:
                for i in range(right, left - 1 , -1):
                    result.append(matrix[bottom][i])
                bottom -= 1

            # Moving bottom to top across left column
            if left <= right:
                for i in range(bottom, top -1, -1):
                    result.append(matrix[i][left])
                left += 1
        return result

        

    