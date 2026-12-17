class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_vals = [0] * 26
        s2_vals = [0] * 26

        for i in range(len(s1)):
            s1_vals[ord(s1[i]) - ord('a')] += 1
            s2_vals[ord(s2[i]) - ord('a')] += 1

        print(s1_vals)
        print(s2_vals)

        if s1_vals == s2_vals:
            return True
        
        l = 0
        for r in range(len(s1), len(s2)):
            s2_vals[ord(s2[r]) - ord('a')] += 1
            s2_vals[ord(s2[l]) - ord('a')] -= 1
            if s1_vals == s2_vals:
                return True
            l += 1
        return False
        