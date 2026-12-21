class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        
        # Initialize a counter
        count = 0
        n = len(nums)
        # Iterate through the list
        for i in range(n):
            # Compare the current element with all following elements.
            for j in range(i+1, n):
                # Check if the values are equal and the product
                # of their indices is divisible by k.
                if nums[i] == nums[j] and (i*j) % k == 0:
                    # Increment counter
                    count += 1
        # Return total divisible pairs
        return count
