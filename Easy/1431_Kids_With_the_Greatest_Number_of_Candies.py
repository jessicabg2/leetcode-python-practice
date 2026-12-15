class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        # Create empty list
        output = []
        # Variable for max number of candies in the list
        greatest = max(candies)
        # Iterate through each candy
        for candy in candies:
            # Find if the actual candy with the extra candies represent the greatest number of candies (return True)
            if candy + extraCandies >= greatest:
                output.append(True)
            # If not, it is not the greatest number of candies
            else:
                output.append(False)
        return output
