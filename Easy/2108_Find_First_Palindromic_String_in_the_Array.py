class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        # Iterate through each string in the list
        for word in words:
            # Compare if the word is a palindromic
            if word == word[::-1]:
                # Return the first palindromic word found
                return word
        # If no such string, return an empty string
        return ""
