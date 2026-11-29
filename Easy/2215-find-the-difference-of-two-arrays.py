class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        # Convert to set to eliminate duplicates
         set_1 = set(nums1)
         set_2 = set(nums2)
        # Find distinct elements of the other set
         list_1 = list(set_1 - set_2)
         list_2 = list(set_2 - set_1)
        # Create 2D list
         matrix = [list_1, list_2]
         return matrix
