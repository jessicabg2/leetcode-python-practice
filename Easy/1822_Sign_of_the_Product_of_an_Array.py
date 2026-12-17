class Solution:
    def arraySign(self, nums: list[int]) -> int:
        # Define function that evaluates the conditions
        def signFunc(product):
            if product > 0:
                return 1
            if product < 0:
                return -1
            if product == 0:
                return 0
        # Initialize variable in 1 to get the product of nums
        x = 1
        # Iterate through nums
        for num in nums:
            # Multiply the actual number with x 
            x = num * x
        # Call and return the function
        return signFunc(x)
