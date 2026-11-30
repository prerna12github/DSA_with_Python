class Solution:
    def longestBalanced(self, nums: List[int]) -> int:

        maxL = 0
        n = len(nums)
        for i in range(n):
            even = set()
            odd = set()
            for j in range(i,n):
                if nums[j] % 2 == 0:
                    even.add(nums[j])
                else:
                    odd.add(nums[j])
                if len(even) == len(odd):
                    maxL = max(maxL,j-i+1)
        return maxL                    
        