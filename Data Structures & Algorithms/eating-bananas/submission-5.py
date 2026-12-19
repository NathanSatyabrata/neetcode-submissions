import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # upper bound of k
        hi = max(piles)
        lo = 1
        rate = max(piles)

        while lo <= hi:
            mid = (lo + hi) // 2

            total_time = 0
            for i in range(len(piles)):
                total_time += math.ceil(piles[i] / mid)
            
            if total_time > h:
                lo = mid + 1
            else:
                hi = mid - 1
                rate = min(mid, rate)
        return rate

            

        