class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo = 0
        hi = len(matrix) - 1
        rowSearch = None

        while lo <= hi:
            row = (lo + hi) // 2
            
            lo2 = 0
            hi2 = len(matrix[row]) - 1

            if target < matrix[row][0]:
                hi = row - 1
            elif target > matrix[row][-1]:
                lo = row + 1
            else:
                rowSearch = matrix[row]
                break

        if rowSearch == None:
            return False
        
        lo2 = 0
        hi2 = len(rowSearch) - 1

        while lo2 <= hi2:
            mid = (lo2 + hi2) // 2

            if rowSearch[mid] == target:
                return True
            elif rowSearch[mid] > target:
                hi2 = mid - 1
            else:
                lo2 = mid + 1

        return False
        