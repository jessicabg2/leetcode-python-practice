class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        
        # Find frequencies of the strings
        freq = Counter(s)
        # If max and min of the frequencies are equal, then they have an equal number of ocurrencies
        return min(freq.values()) == max(freq.values())
