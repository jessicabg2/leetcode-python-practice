class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        #Create a set of the  list
        arr = set (nums)
        #Create a loop to search for the largest number with a -k partner
        while arr:
            # Find the largest number in the array
            large = max(arr)
            # Find its negative partner
            if -(large) in arr:
                #Return largest number
                return large
            # Discard largest number with no -k partner
            else:
                arr.discard(max(arr))
        # No k and -k found
        return -1
