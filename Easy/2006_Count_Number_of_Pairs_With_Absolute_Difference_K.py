class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        
        # Initialize counter
        count = 0
        # Iterate through two numbers
        for i, num1 in enumerate(nums):
            for j, num2 in enumerate(nums):
                # Find if absolute differences of 1st and 2nd number equals k
                if i < j and abs(num1 - num2) == k:
                    # If true, add one to the counter
                    count += 1
        # Return the count number of pairs with absolute difference K
        return count
