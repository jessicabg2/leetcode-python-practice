from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:

        # Count how many times each character appears in the string
        freq_s = Counter(s)

        # Iterate through the string to obtain each index and character
        for i, char in enumerate(s):

            # If the character appears only once, return its index
            if freq_s[char] == 1:
                return i

        # Return -1 if no unique character is found
        return -1
