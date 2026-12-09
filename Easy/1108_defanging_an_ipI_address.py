class Solution:
    def defangIPaddr(self, address: str) -> str:
        
        # Use replace to find '.' and change them for '[.]'
        return address.replace('.', '[.]')
