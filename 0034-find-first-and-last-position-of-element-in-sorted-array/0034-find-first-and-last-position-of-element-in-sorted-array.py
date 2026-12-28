class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
          n = len(nums)
          left_index = self.left_sorted(nums,target,n)
          right_index = self.right_sorted(nums,target,n)
          return [left_index,right_index]

    def left_sorted(self,nums,target,n):   
        l = 0
        r = n-1
        left_index = -1
        while l <= r:
            mid = l + (r-l)//2
            if target == nums[mid]:
                left_index = mid
                r = mid - 1
            elif target > nums[mid]:
                l = mid + 1
            else:
                r = mid -1
        return left_index

    def right_sorted(self,nums,target,n):   
        l = 0
        r = n-1
        right_index = -1
        while l <= r:
            mid = l + (r-l)//2
            if target == nums[mid]:
                right_index = mid
                l = mid + 1
            elif target > nums[mid]:
                l = mid + 1
            else:
                r = mid -1
        return right_index
           







        