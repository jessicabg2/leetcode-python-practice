class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        # Create an empty list
        output = []
        # Iterate through the sentecence
        for sentence in sentences:
            # Initialize count in 1 because we will count the spaces to get the word length
            count = 1
            # Iterate through each char of the string
            for char in sentence:
                # Add 1 to count if a space is found in the sentence
                if char == ' ':
                    count += 1
            # Add the length of each sentence
            output.append(count)
        # Return the maximum numbers of words
        return max(output)
