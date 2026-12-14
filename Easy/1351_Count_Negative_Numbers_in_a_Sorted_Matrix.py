class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        
        # Initialize counter
        count = 0
        # Iterate through matrix
        for list in grid:
            # Iterate through list
            for num in list:
                # Find negative numbers
                if num < 0:
                    count += 1
        # Return the total negative numbers in the matrix
        return count
