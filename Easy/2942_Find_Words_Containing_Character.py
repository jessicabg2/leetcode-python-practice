class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        
        # Create an empty list
        output = []
        # Iterate through the list to get each index and word
        for i, word in enumerate(words):
            # If the word contains x, append its index
            if x in word:
                output.append(i)
        return output
