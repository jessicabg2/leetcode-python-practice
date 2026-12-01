class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        
        # Stores the total number of good pairs
        result = 0
        # Hash map of frequency
        count = {}   

        # Iterate through each number in the array
        for num in nums:
             # Check if we have seen this number before
            if num in count:
                # Add one pair for each previous occurrence
                result += count[num]
                # Update the frequency of this number
                count[num] += 1
            else:
                # initialize its frequency for first ocurrence
                count[num] = 1
         # Return the total number of good pairs
        return result
