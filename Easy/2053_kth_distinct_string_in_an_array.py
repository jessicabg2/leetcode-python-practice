class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Count frequencies of each word
        count = Counter(arr)
        # Initialize a variable for unique elements
        unique = []
        # Found unique elements when frequency is equal to 1
        for word, i in count.items():
            if i == 1:
                unique.append(word)
        # Iterate through list to find the kth position
        for i, word in enumerate(unique):
            if i == (k-1):
                return word 
        return ""
