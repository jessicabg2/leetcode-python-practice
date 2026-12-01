class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        # Create empty dictionary
        freq = {}
        # Initialize variables
        max = 0
        result = 0

        # Iterate through each number
        for num in nums:
            # Add frequencies of numbers in dictionary
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        #Calculate max frequency and associated number
        for num, i in freq.items():
            if i > max:
                max = i
                result = num
        return result
