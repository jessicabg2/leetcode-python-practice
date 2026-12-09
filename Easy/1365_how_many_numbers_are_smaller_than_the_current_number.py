class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        
        output = []

        # Compare each number with all other numbers
        for i in nums:
            count = 0
            # Count how many numbers are smaller than the current number
            for j in nums:
                if j < i:
                    count += 1
            # Store the count for the current number
            output.append(count)
