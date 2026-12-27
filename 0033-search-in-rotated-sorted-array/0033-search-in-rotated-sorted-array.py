class Solution:
    def search(self, nums: list[int], target: int) -> int:

        n = len(nums)
        l = 0
        r = n-1
        while l <=r :
            mid = l + (r-l)//2
            if nums[mid] == target:
                return mid
            if nums[l] <= nums[mid]:        #left part sorted
                 if nums[l] <= target and target<= nums[mid]:
                    r = mid-1
                 else:
                    l = mid+1
            else:                           #right part sorted
                 if nums[mid] <= target and target <= nums[r]:
                    l = mid+1
                 else:
                    r = mid-1
        return -1                    
        