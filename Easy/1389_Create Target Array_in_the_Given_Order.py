class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        
        # Create an empty list
        target = []
        # Variable for the length of nums
        n = len(nums)
        # Iterate through the range of n
        for i in range(n):
            # For each iteration at its respective index, insert the value of nums[i] in the target
            target.insert(index[i], nums[i])
        # Return list
        return target
