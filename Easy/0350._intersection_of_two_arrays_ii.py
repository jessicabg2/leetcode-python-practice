class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:

        # Create a hash map to store frequencies
        freq1, freq2 =  Counter(nums1), Counter(nums2)
        # Initialize list 
        output = []

        # iterate through each number of freq1
        for num in freq1:
            # Look only for the coincidences 
            if num in freq2: 
                # Get the amount of time the number appears in both arrays
                count = min(freq1[num], freq2[num])
                # Aggregate the common number by the times it appears in both arrays
                for i in range(count):
                    output.append(num)
        return output
