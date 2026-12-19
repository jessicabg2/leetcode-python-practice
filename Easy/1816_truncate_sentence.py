class Solution:
    def truncateSentence(self, s: str, k: int) -> str:

        # Made the string a list separated by the spaces
        new = s.split()
        # Create new list containing the first k words
        output = new[0:k]
        # Transform list to string (join the words with spaces) and return output
        return " ".join(output)
