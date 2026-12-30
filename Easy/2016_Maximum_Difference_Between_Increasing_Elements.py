class Solution:
    def maximumDifference(self, nums: list[int]) -> int:

        # Get the length of the list
        n = len(nums)

        # Initialize the maximum difference as -1 in case no valid pair exists
        largest = -1

        # Iterate through each element
        for i in range(n):

            # Compare the current element with the elements after it
            for j in range(i + 1, n):

                # Check if the second element is greater than the first
                if nums[i] < nums[j]:

                    # Calculate the difference and keep the largest one
                    largest = max(largest, nums[j] - nums[i])

        # Return the largest difference or -1 if no valid pair was found
        return largest
