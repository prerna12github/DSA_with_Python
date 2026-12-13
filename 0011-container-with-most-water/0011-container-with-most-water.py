class Solution:
    def maxArea(self, height: list[int]) -> int:

        n = len(height)
        i = 0
        j = n-1
        max_water = 0
        while i < j:
            w = j - i
            h = min(height[i],height[j])
            area = w * h
            if height[i] > height[j]:
                j = j - 1
            else:
                i = i + 1
            max_water = max(max_water,area)
        return max_water            
        