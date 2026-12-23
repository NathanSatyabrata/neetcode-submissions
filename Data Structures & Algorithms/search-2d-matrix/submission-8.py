class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        # search for the row

        lo = 0
        hi = len(matrix) - 1
        while lo < hi:
            mid = (lo + hi) // 2

            if matrix[mid][0] <= target and target <= matrix[mid][-1]:
                lo = mid
                break
            
            if matrix[mid][-1] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        
        if matrix[lo][0] > target or target > matrix[lo][-1]:
            return False

        lo2 = 0
        hi2 = len(matrix[lo]) - 1

        while lo2 <= hi2:
            mid2 = (lo2 + hi2) // 2

            if matrix[lo][mid2] == target:
                return True
            elif matrix[lo][mid2] < target:
                lo2 = mid2 + 1
            else:
                hi2 = mid2 - 1
        
        return False

        