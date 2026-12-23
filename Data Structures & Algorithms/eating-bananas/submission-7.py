class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        largest = upper = max(piles)
        l = 1

        while l <= upper:
            mid = (l + upper) // 2
            s = 0

            for i in range(len(piles)):
                s += math.ceil(piles[i]/mid)

            if s > h:
                l = mid + 1
            else:
                largest = min(mid, largest)
                upper = mid - 1


        return largest
        