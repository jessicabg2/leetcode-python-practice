class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Iterate through the original list
        for num in nums:
        # Check if the current element is zero
            if num == 0:
                # Remove the first occurrence of zero
                nums.remove(num)
                # Move the zero to the end of the list
                nums.append(num)
