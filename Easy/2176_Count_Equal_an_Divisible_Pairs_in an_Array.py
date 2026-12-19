class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        
        # Initialize a counter
        count = 0
        # Iterate through the list
        for i, num in enumerate(nums):
            # Iterate through the list again
            for j, num2 in enumerate(nums):
                # Establish conditions to not repeat pairs already compared, find which ones are equal and divisible
                if i < j and num == num2 and (i*j) % k == 0:
                    # Increment counter
                    count += 1
        # Return total divisible pairs
        return count
