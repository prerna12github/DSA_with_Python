class Solution:

    def leftMax_Array(self,height,n):
        leftArray = [0]*n
        leftArray[0] = height[0]
        for i in range(1,n):
            leftArray[i] = max(leftArray[i-1],height[i])
        return leftArray    

    def rightMax_Array(self,height,n):
        rightArray = [0]*n
        rightArray[n-1] = height[n-1]
        for i in range(n-2,-1,-1):
            rightArray[i] = max(rightArray[i+1],height[i])
        return rightArray     
 
    def trap(self, height: list[int]) -> int:
        n = len(height)
        left_max = self.leftMax_Array(height,n)
        right_max = self.rightMax_Array(height,n)
        summ = 0
        for i in range(n):
            h = min(left_max[i],right_max[i]) - height[i]
            summ = summ + h
        return summ    

        