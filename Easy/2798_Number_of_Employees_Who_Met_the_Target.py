class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:

        # Initialize a counter to find the number of employees that meet the target 
        count = 0
        # Iterate through the hours
        for hour in hours:
            # If it meet the target, add one to the counter
            if hour >= target:
                count += 1
        return count
