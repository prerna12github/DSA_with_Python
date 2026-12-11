class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        left = 0
        max_len  = 0
        hmap = {}
        for right in range(n):
            hmap[s[right]] = hmap.get(s[right],0) + 1
            while hmap[s[right]] > 1:
                hmap[s[left]] = hmap[s[left]] - 1
                left = left +1
            max_len = max(max_len,right-left+1)   
        return max_len     
        