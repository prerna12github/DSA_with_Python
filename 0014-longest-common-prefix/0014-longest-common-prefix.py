class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        strs.sort()
        n = len(strs)
        first = strs[0]
        last = strs[n-1]
        result = ""
        for char in range (len(first)):
            if first[char] == last[char]:
                result = result + first[char]
            else:
                break
        return result            
