class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:

        n = len(nums)
        nums.sort()
        closest_sum = nums[0] + nums[1] + nums[2]
        for i in range(n):
            left = i + 1
            right = n-1
            while left < right :
                 total = nums[i] + nums[left] + nums[right]
                 if abs(total-target) < abs(closest_sum - target):
                    closest_sum = total
                 elif total < target:
                    left = left + 1
                 elif total > target:
                    right = right -1
                 else:
                    return total
        return closest_sum                  




        