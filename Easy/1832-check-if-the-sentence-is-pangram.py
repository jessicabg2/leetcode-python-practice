class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        # Get all the letters from the alphabet
        alph = set(string.ascii_lowercase)
        # Eliminate duplicates from the sentences
        sentence_s = set(sentence)
        # Compare length (sentence length should be greater than or equal to alph length)
        if len(sentence_s) < len(alph):
            return False
        # Check if the sentence contains all alphabet letters
        elif sentence_s == alph:
            return True
