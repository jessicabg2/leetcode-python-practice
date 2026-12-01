class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        # Calculate the expected number of elements (including the missing one)
        n = len(nums) + 1
        # Calculate the sum of all numbers in the array
        sum_nums = sum(nums)
        # Calculate the expected sum of numbers from 0 to n-1
        sum_range = sum(range(0,n))
        # Find the missing number by subtracting the actual sum from the expected sum
        mv = sum_range - sum_nums 
        return mv
