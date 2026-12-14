class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        unique = {}

        l = 0
        res = 0

        for r in range(len(s)):
            unique[s[r]] = unique.get(s[r], 0) + 1
            most_common = max(unique.values())

            while (r - l + 1) - most_common > k:
                unique[s[l]] -= 1
                most_common = max(unique.values())
                l += 1
    
            res = max(res, r - l + 1)
            
        return res