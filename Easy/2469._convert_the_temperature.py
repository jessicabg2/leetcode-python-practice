class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
         # Calculate kelvin and fahrenheit
         kelvin = celsius + 273.15
         fahrenheit = celsius * 1.80 + 32.00
         # Create a list in the corresponding order
         ans = [kelvin, fahrenheit]
         # Return de array ans
         return ans
