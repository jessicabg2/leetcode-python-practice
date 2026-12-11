class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        # Create empty list
        output = []
        # Initialize variable for running sum
        res = 0
        # Iterate through each number and it index
        for i, num in enumerate(nums):
            # If we are in the first index, append the first num
            if i == 0:
                res = num
                output.append(num)
            # Append the running sum
            else:
                res += num 
                output.append(res)
        return output
