class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        
        # Create empty list
        wealth = []

        # Iterate through each account
        for customer in accounts:
            total = 0
            # Iterate through each customes
            for money in customer:
                # Sum the total amount of money per customer
                total += money
            # Add the total money of each customer in the list
            wealth.append(total)
        # Return the richest customer wealth 
        return max(wealth)
