class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        # Iterate through the list with its index
        output = []
        # Keep the first element unchanged
        for i, num in enumerate(nums):
            if i == 0:
                output.append(nums[i])
            # Calculate the cumulative sum up to the current index    
            else:
                save = sum(nums[0:i+1]) 
                output.append(save)
        return output
