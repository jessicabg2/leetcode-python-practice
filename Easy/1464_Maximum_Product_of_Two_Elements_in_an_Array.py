class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        # Get the length of the list
        n = len(nums)

        # Initialize the maximum product
        largest = 0

        # Iterate through the list
        for i in range(n):

            # Compare each element with the elements after it
            for j in range(i + 1, n):

                # Calculate the product and keep the largest value
                largest = max(largest, (nums[i] - 1) * (nums[j] - 1))

        # Return the maximum product
        return largest
