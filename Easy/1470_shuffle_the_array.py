class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        
        # Divide the original list into two halves
        num1 = nums[0:n]
        num2 = nums[n:]
        # Create an empty list to store the shuffled elements
        res = []
        # Iterate through both lists simultaneously
        for n1, n2 in zip(num1, num2):
             # Add one element from the first half
            res.append(n1)
            # Add the corresponding element from the second half
            res.append(n2)
        # Return the new shuffled list
        return res
