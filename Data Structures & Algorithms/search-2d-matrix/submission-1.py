class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        lo = 0
        hi = rows * cols

        while lo < hi: 
            mid = lo + (hi - lo) // 2
            row = mid // cols
            col = mid % cols
            if matrix[row][col] > target:
                hi = mid
            elif matrix[row][col] < target:
                lo = mid + 1
            else: 
                return True
        return False 