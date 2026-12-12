class Solution:
    def defangIPaddr(self, address: str) -> str:
        
        # Use replace() method for strings
        return address.replace(".","[.]")
