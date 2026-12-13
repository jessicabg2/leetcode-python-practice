class Solution:
    def findNumbers(self, nums: list[int]) -> int:

        # Initialize variable
        count = 0
        # Iterate through numbers
        for num in nums:
            # Find even numbers according to the digit length
            if len(str(num)) % 2 == 0:
                # Add 1 to the counter
                count += 1
        return count
