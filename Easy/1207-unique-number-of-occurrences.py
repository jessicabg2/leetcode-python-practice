class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:

        # Initialize an empty Hash Map to store numbers and their frequencies
        freq = {}

        # Iterate through the array to count the frequency of each number
        for num in arr:
            # If the number already exists, increment its frequency
            if num in freq:
                freq[num] += 1
            # Add the number to the Hash Map with frequency 1
            else:
                freq[num] = 1
        # Compare length of set (unique ocurrencies) with a list (can contain non-unique occurrences)
        if len(set(freq.values())) == len(list(freq.values())):
            return True
        else:
            return False
