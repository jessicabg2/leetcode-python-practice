class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        # Initialize an empty list
        res = []
        # Iterate through each word in the input list
        for word in words:
            # Add the word if the result is empty or it is not an anagram of the last added word
            if not res or sorted(word) != sorted(res[-1]):
                 # Keep the word in the result
                res.append(word)
        # Return the filtered list
        return res
