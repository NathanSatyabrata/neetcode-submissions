import math

class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        res = math.inf

        while l <= r:
            mid = (l + r) // 2

            # if middle value is bigger then right, then scrap left side
            # if middle value is smaller than or equal to right
            # middle could be minimum
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                res = min(res, nums[mid])
                r = mid - 1
        return res
            




        