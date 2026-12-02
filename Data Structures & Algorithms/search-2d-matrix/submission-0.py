class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i=0
        j=(len(matrix)*len(matrix[0]))-1
        while(i<=j):
            mid=(i+j)//2
            row=mid//len(matrix[0])
            clo=mid%len(matrix[0])
            if matrix[row][clo]==target:
                return True
            elif matrix[row][clo]>target:
                j=mid-1
            else:
                i=mid+1
        return False
        