class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        XOR = 0
        for ch in s:
            XOR = XOR^ord(ch)
        for char in t:
            XOR = XOR^ord(char)
        return chr(XOR)        
        