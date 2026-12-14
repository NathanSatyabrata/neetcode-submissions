from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0

        strings1 = Counter(s1)

        for r in range(len(s1) - 1, len(s2)):
            strings2 = Counter(s2[l:r + 1])

            if strings1 == strings2:
                return True
            l+=1

        return False
        