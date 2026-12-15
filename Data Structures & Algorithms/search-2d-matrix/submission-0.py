class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo = 0
        hi = len(matrix)

        while lo < hi: 
            mid = lo + (hi - lo) // 2
            if matrix[mid][0] > target:
                hi = mid
            else:
                l = 0
                r = len(matrix[mid])
                while l < r:
                    mid2 = l + (r - l) // 2
                    if matrix[mid][mid2] == target:
                        return True
                    elif matrix[mid][mid2] > target:
                        r = mid2
                    else:
                        l = mid2 + 1
                lo = mid + 1

        return False 