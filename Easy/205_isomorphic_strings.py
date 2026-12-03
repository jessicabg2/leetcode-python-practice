class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        
        # Create empty dictionaries
        s1, s2 = {}, {}

        # Iterate the trough the string's lenght range
        for i in range(len(s)):
            # Define local variables for the char we are iterating through
            c1, c2 = s[i], t[i]
            
            # If there is a value that was already mapped and its different from the opposite string char, then, it is not isomorphic
            if ((c1 in s1 and s1[c1] != c2) or (c2 in s2 and s2[c2] != c1)):
                return False
            # Add the opposite string value for the actual character (key)
            s1[c1] = c2
            s2[c2] = c1
        return True       
