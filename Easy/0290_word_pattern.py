class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        # Create an empty dictionary for pattern and s
        pd = {}
        sd = {}
        # Use split to divide words in s
        s1 = s.split()

        # Lengths should be equal
        if len(pattern) != len(s1):
            return False
        # Iterate pattern length number of times
        for i in range(len(pattern)):
            # Create variable for the positions of the char in pattern and word in s
            c, w = pattern[i], s1[i]
            # If the value is already assigned and the new value is different from the previous one, then it is not a word pattern
            if ((c in pd and pd[c] != w) or (w in sd and sd[w] != c)):
                return False
            # Create bijection
            pd[c] = w
            sd[w] = c
        return True
