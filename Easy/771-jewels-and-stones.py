class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
    
        validate = 0
        for i in jewels:
            for j in stones:
                if i == j:
                    validate += 1
        return validate
