class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        # Store the starting altitude
        rt = [0]

        # Initialize the current altitude
        v = 0

        # Calculate and store the altitude after each change
        for i in range(len(gain)):
            v += gain[i]
            rt.append(v)

        # Return the highest altitude reached
        return max(rt)
