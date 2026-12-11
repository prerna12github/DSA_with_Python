class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        hmap = {}
        for i in range(n):
            diff = target - nums[i]
            if diff not in hmap:
                hmap[nums[i]] = i
            else:
                return [hmap[diff],i]    
           



        