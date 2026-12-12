class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        # Initialize variable
        x = 0
        # Iterate through the list
        for operator in operations:
            # Sum 1 to x if ++ is found
            if operator == 'X++' or operator == '++X':
                x += 1
            # Substract 1 to x if -- is found
            if operator == 'X--' or operator == '--X':
                x -= 1
        return x
