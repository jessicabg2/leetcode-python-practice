class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        
        # Create hash map for frequencies
        freq1, freq2 = Counter(words1), Counter(words2)
        # Get the words that have a frequency of 1 in both dictionaries and transform them to sets to find the intersections. Return de length of the intersections
        return len({word for word, frequency in freq1.items() if frequency == 1} & {word for word, frequency in freq2.items() if frequency == 1})
