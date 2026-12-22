class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        # Length of the matrix
        n = len(mat)
        # Initialize variable for total
        total = 0
        # Iterate through the range of n
        for i in range(n):
            # Sum the values for the principal diagonal
            total += mat[i][i] 
            # Avoid repeating indices
            if i != n-1-i:
                # Sum the missing values of the second diagonal
                total += mat[i][n-1-i]
        return total
