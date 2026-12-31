from collections import Counter

class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:

        # Count the required frequency of each character in "balloon"
        b = Counter("balloon")

        # Count the available frequency of each character in text
        t = Counter(text)

        # Initialize the minimum number of words that can be formed
        small = float('inf')

        # Iterate through each required character
        for char in "balloon":

            # Divide available occurrences by required occurrences
            # and keep the smallest number of complete words
            small = min(small, t[char] // b[char])

        # Return the maximum number of times "balloon" can be formed
        return small
