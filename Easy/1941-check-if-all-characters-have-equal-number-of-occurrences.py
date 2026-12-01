class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        
        # Create an empty Hash Map to store frequencies
        freq = {}
        # Initialize a variable to track the expected frequency
        good = 0
        
        # Count the occurrences of each character in the string
        for c in s:
            if c in freq:
                freq[c] += 1
            else:
                freq[c] = 1

        # Check whether all characters have the same frequency
        for c,i in freq.items():
            # Set the expected frequency using the first character
            if good == 0:
                good = i
             # Return False if any character has a different frequency
            elif i != good:
                return False
        # Return True if all character frequencies are equal
        else:
             return True
