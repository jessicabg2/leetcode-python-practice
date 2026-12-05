class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        # Combine both strings and split them in individual words
        s = Counter((s1 + " " + s2).split())
        # Return the words that appear exactly once
        return[word for word, i in s.items() if i == 1]
       
