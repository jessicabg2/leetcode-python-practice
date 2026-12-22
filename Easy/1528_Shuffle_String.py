class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        
        # Length of the word
        n = len(s)
        # Create a list with n spaces
        output = [""] * n
        # Iterate through the range of the length of the word
        for i in range(n):
            # Select the character and put them in de indices position in the output list
            output[indices[i]] = s[i]
        # Convert the list to a string
        return "".join(output)
