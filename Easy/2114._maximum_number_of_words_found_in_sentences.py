class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        
        # Initialize variable for maximum
        maxi = 0
        # Iterate through each sentence
        for sentence in sentences:
            # Create local variable for the sentence length
            length = len(sentence.split())
            # Update maximum length
            if length >  maxi:
                maxi = length
        # Return the maximum number of words that appear in a single sentence
        return maxi
