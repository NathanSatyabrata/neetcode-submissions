class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        # search for the row, lo will be the row to search
        lo = 0
        hi = len(matrix) - 1

        while lo <= hi:
            mid = (lo + hi) // 2

            if matrix[mid][-1] < target:
                lo = mid + 1
            else:
                hi = mid -1
        if lo >= len(matrix):
            return False

        row = matrix[lo]
        lo2 = 0
        hi2 = len(matrix[lo]) - 1

        while lo2 <= hi2:
            mid2 = (lo2 + hi2) // 2

            if row[mid2] == target:
                return True
            elif row[mid2] > target:
                hi2 = mid2 - 1
            else:
                lo2 = mid2 + 1
        return False


        