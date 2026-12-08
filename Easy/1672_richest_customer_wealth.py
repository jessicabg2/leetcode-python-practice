class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        
        w = []
        # Iterate through each customer's accounts
        for l in accounts:
            res = 0
            # Calculate the customer's total wealth
            for num in l:
                res += num  
            # Store the customer's total wealth
            w.append(res)
        # Return the maximum wealth
        return max(w)
