import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #time taken to finish a x bananas in a pile with eating rate of k:
        # ceil(x/k) hours
        # upper bound for k: largest value in piles
        upper_k = max(piles)
        
        lo = 1
        hi = upper_k
        while lo < hi:
            mid = (lo + hi) // 2

            time_taken = 0
            for i in range(len(piles)):
                time_taken += math.ceil(piles[i]/mid)
            
            if time_taken > h:
                lo = mid + 1
            else:
                hi = mid
        return lo




        