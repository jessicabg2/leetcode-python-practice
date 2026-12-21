class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        
        # Convert lists to strings and compare if they are equivalent
        if "".join(word1) == "".join(word2):
            return True
        return False
