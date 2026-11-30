class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        #Create dictionary
        freq = {}
        # Count how many times each number appears in the list
        freq = Counter(nums)
        # Sum only the numbers that appear exactly once
        return sum(num for num, frequency in freq.items() if frequency == 1)
