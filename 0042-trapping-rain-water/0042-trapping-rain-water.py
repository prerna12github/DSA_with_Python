class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        summ  = 0
        left_max = self.get_left_maxArray(height,n)
        right_max = self.get_right_maxArray(height,n)
        for i in range(n):
            h = min(left_max[i],right_max[i])-height[i]
            summ = summ + h
        return summ    

    def get_left_maxArray(self,height,n):
        left_max = [0]*n
        left_max[0] = height[0]
        for i in range(1,n):
            left_max[i] = max(left_max[i-1],height[i])
        return left_max        

    def get_right_maxArray(self,height,n):
        right_max = [0]*n
        right_max[n-1] = height[n-1]
        for i in range(n-2,-1,-1):
            right_max[i] = max(right_max[i+1],height[i])
        return right_max       

            



        