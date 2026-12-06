class Solution:
    def findValidPair(self, s: str) -> str:
        
        # Count frequencies of each number
        count = Counter(s)
        # Iterate through two numbers at the same time (we need -1 because the final iteration will be wrong since the next i+1 will not exist)
        for i in range(len(s) - 1):
            # Variables for the number in the actual i
            n1,n2 = s[i], s[i+1]
            # If first digit is not equal to the second and each digit in the pair appears in s exactly as many times as its numeric value return both numbers ''
            if (n1 != n2 and int(n1) == count[n1] and int(n2) == count[n2]):
                return n1 + n2
        # If there no a valid pair, then return ''
        return ''
