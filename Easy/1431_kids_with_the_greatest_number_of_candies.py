class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        # Create an empty list for the boolean list output 
        output = []
        # Varable to calculate max number from candies list
        greatest = max(candies)

        # Iterate through candies list
        for num in candies:
            # Find if tha actual number with the extra candies are the greatest among the list 
            if num + extraCandies >= greatest:
                # Save it as true
                output.append(True)
            # If it is not the greatest, save it as false
            else:
                output.append(False) 
        return output 
