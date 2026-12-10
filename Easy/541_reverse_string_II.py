class Solution:
    def reverseStr(self, s: str, k: int) -> str:

        # Convert the string into a list of characters
        chars = list(s)

        # Iterate through the string in steps of 2k
        for i in range(0, len(chars), 2 * k):

            # Reverse the first k characters of each 2k segment
            chars[i:i+k] = chars[i:i+k][::-1]

        # Convert the list back into a string
        return "".join(chars)
