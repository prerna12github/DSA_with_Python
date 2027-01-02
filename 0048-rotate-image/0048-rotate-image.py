class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        m = len(matrix)
        n = m
        for i in range(m):
            for j in range(i+1,n):
                #transpose
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for i in range(m): 
            #reverse       
            matrix[i].reverse()        
        