class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        maxl = 0
        for i in range(n):
            freq = [0]*26
            for j in range(i,n):
                freq[ord(s[j]) - ord('a')] += 1
                if self.checkBalanced(freq):
                   maxl = max(maxl,j-i+1)
        return maxl        
    def checkBalanced(self,freq):
        common = 0
        for i in range(26):
           if freq[i] == 0:
              continue
           if common == 0:
            common = freq[i]
           elif freq[i] != common:
            return False
        return True                       

        