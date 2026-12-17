class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        
        # Initialize counter
        count = 0
        # Get index and numbers of i
        for i, num1 in enumerate(nums):
            # Get index and numbers of j
            for j, num2 in enumerate(nums):
                # Find pairs without duplicating them
                if i < j and num1 == num2:
                    count += 1
        return count
