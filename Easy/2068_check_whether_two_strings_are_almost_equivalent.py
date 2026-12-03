class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:

        # Create hash map to count frequencies
        freq1, freq2 = Counter(word1), Counter(word2)

        # Iterate through the set of strings that appears in both lists
        for i in set(list(freq1.keys()) + list(freq2.keys())):
            # If the substraction is more than 3, then the string are not equivalent
            if  abs(freq1[i] - freq2[i]) > 3:
                return False
        return True
