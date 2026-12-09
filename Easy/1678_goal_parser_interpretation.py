class Solution:
    def interpret(self, command: str) -> str:

        # Replace () and (al) for o and al respectively
        return command.replace('()', 'o').replace('(al)', 'al')
