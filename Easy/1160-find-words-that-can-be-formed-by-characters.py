class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        # Count the occurrences of each character
        count_chars = Counter(chars)
        # Initialize the output in 0
        output = 0

        # Iterate through each word and create a dictionary that restarts per word 
        for string in words:
            dicc_word = defaultdict(int)
            good = True
            
            # Iterate through each character in the word and add the frequency of the character
            for c in string:
                dicc_word[c] += 1
                # Break loop if the char of the word is not in the chars given or if the frequency of the char(word) is greater than the char given frequency
                if c not in count_chars or dicc_word[c] > count_chars[c]:
                    good = False
                    break
            # Add length of the good strings to the output
            if good:
                output += len(string)         
        return output
