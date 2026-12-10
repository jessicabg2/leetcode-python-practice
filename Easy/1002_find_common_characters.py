class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        
        # Create an empty list to store the Counter of each word
        count = []
        # Count the frequency of each character in every word
        for word in words:
            c = Counter(word)
            count.append(c)
        # Initialize common with the Counter of the first word
        common = count[0] 
        # Compare the common characters with each remaining Counter and keep the common chars
        for word in count[1:]:
            common = word & common
        # Convert the Counter into a list, including repeated characters
        return  list(common.elements())
