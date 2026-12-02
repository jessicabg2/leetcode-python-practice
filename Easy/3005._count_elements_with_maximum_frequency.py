class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        
        # Create a hash map to count frequencies of nums
        freq = Counter(nums)
        # Find de maximum frecuency value
        max_f = max(freq.values())
        # Return the sum of the values with the maximum frequency
        return sum(count for count in freq.values() if count == max_f)
