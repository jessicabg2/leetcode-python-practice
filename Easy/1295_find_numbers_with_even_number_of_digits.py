class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        
        # Initialize variable to count even numbers
        count = 0

        # iterate through list
        for num in nums:
            # Find even numbers according to the length of the digits
            if len(str(num)) % 2 == 0:
                # Count even appearances
                count += 1
        return count
