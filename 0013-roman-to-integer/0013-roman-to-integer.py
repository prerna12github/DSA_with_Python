class Solution:
    def romanToInt(self, s: str) -> int:

        hmap ={
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        result = 0
        for i in range (len(s)):
            if i + 1 < len(s) and hmap[s[i]] < hmap[s[i+1]]:
                result = result - hmap[s[i]]
            else:
                result = result + hmap[s[i]]        
        return result                            



        