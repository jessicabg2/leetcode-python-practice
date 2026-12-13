class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        
        # Create empty list
        output = []
        # Iterate through one number
        for num in nums:
            # Initialize counter
            count = 0
            # For each number, compare it with every element in nums.
             # The inner loop starts again from the beginning each time.
            for num2 in nums:
                # Find and count smaller numbers
                if num2 < num:
                    count += 1
            # Append the count of numbers smaller than the current number.
            output.append(count)
        return output        
