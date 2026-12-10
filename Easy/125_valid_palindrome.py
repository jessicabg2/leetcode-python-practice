class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # Lowercase all chars
        s1 = s.lower()
        # Create an empty string
        res = ""

        # Iterate through the string range
        for i  in range(len(s1)):
            # Save alphanumeric chars in the new string
            if s1[i].isalnum():
                res += s1[i]
        # Return the result of the comparison between the reversed string and the normal string
        return res[::-1] == res:
