class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        # Create an empty array
        ans = []
        # Iterate through nums length 
        for i in range(len(nums)):
            # Get the value at the index stored in nums[i].
            ans.append(nums[nums[i]])
        return ans
