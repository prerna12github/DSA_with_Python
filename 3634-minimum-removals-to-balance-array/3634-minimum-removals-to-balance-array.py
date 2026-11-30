class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        n = len(nums)
        nums.sort()
        minEle = nums[0]
        maxEle = nums[0]
        i = 0
        j = 0
        L = 1
        while j<n:
            minEle = nums[i]
            maxEle = nums[j]
            while i<j and maxEle>k*minEle:
                i = i +1
                minEle = nums[i]
            L = max(L,j-i+1)
            j = j +1
        return n-L        
             

        