class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
      # Create empty dictionaries to keep the start and destination of each list
      start = {}
      end = {}

      # Find each start and destination city
      for s, d in paths:
        start[s] = 1
        end[d] = 1
      # Iterate through each value in end dictionary
      for value in end:
        # Return destination city (city not repeated in start)
        if value not in start:
            return value
