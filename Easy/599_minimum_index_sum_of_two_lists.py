class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        
        # Create a Hash Map to store each word and its index in list1
        index1 = {word:i for i, word in enumerate(list1)}
        # Initialize the minimum index sum with infinity
        minf = float('inf')
        # Store words with the minimum index sum
        selected = []
        # Iterate through list2 with its indexes
        for j, word in enumerate(list2):
            # Check if the word also exists in list1
            if word in index1:
                # Calculate the sum of both indexes
                total = j + index1[word]
                # If a smaller index sum is found, update the minimum and reset the results
                if total < minf:
                    minf = total
                    selected = [word]
                # If the index sum is equal to the minimum, add the word
                elif total == minf:
                    selected.append(word)
        # Return all words with the minimum index sum
        return selected           
