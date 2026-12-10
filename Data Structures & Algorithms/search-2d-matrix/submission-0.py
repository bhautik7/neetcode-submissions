class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m,n=len(matrix),len(matrix[0])

        low,high=0,m*n-1

        while low<=high:
            mid=(low+high)//2 

            row,col=mid//n,mid%n # convert 1d to 2d

            if matrix[row][col]==target:
                return True
            elif matrix[row][col]>target:
                high=mid-1
            else:
                low=mid+1
        return False

