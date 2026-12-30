from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:

        # Count character frequencies in ransomNote
        r = Counter(ransomNote)

        # Count character frequencies in magazine
        m = Counter(magazine)

        # Return True if every character in ransomNote appears in magazine at least as many times as needed
        return r <= m
