class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        
        # Initialize the variable
        x = 0

        # Iterate through all operations
        for o in operations:
            # Increment x if the operation contains ++
            if o == "X++" or o =="++X":
                x += 1
            # Decrement x if the operation contains --
            elif  o == "--X" or o == "X--":
                x -= 1
         # Return the final value
        return x
        
