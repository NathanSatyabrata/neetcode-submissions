class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo = 0
        hi = len(matrix) - 1

        while lo <= hi:
            row = (lo + hi) // 2
            
            lo2 = 0
            hi2 = len(matrix[row]) - 1

            while lo2 <= hi2:
                mid = (lo2 + hi2) // 2
                if matrix[row][mid] == target:
                    return True
                elif matrix[row][mid] < target:
                    lo2 = mid + 1
                else:
                    hi2 = mid - 1
            
            if matrix[row][0] > target:
                hi = row - 1
            else:
                lo = row + 1
        
        return False
        