class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        # Sum the list twice in a new list
        ans = nums + nums
        return ans
