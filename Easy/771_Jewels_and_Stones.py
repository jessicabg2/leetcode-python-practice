class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        
        # Initialize counter
        count = 0
        # Iterate through each stone
        for stone in stones:
            # Find if the stone is a jewel
            if stone in jewels:
                # Sum 1 to the counter if a jewel is found
                count += 1
        return count 
