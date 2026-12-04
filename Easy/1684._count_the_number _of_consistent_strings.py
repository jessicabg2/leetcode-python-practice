class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        # Create set to represent each character
        allowed_s = set(allowed)
        # Initialize variable for the result
        res = 0
        # Iterate through each character of each word
        for w in words:
            # Create local variable to check consistency
            consistent = True
            for c in w:
                # Update consistent to false if allowed chars are not found in word's chars
                if c not in allowed_s:
                    consistent = False
                    break
            # If word is consistent, add the number of consistent strings to res        
            if consistent == True:
                res += 1
        # Return result
        return res
        
