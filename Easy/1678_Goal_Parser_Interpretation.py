class Solution:
    def interpret(self, command: str) -> str:

        # Replace "()" with "o" and "(al)" with "al"
        # Return the new string without changing the original
        return command.replace("()", "o").replace("(al)", "al")
