class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:

        # Create a counter
        output = 0
        # Iterate through each list of the matrix
        for item in items:
            # Apply conditions according to the respective item index
            if (ruleKey == "type" and ruleValue == item[0])\
                or (ruleKey == "color" and ruleValue == item[1])\
                or (ruleKey == "name" and ruleValue == item[2]):
                # If the rule match, then, add 1 to the counter
                output += 1
        return output
