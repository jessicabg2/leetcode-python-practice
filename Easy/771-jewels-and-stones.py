class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        
        # Initialize output
        validate = 0
        # Nested loop to iterate through each char of jewels and stones
        for i in jewels:
            for j in stones:
                # If a coincidence is found, add 1 to the output
                if i == j:
                    validate += 1
        # Return total value of stones that are jewels            
        return validate

