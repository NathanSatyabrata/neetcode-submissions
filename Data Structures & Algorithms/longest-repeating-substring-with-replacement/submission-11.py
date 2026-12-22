class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        most = 0
        l = 0
        seen = {}
        maxf = 0

        for r in range(len(s)):
            seen[s[r]] = seen.get(s[r], 0) + 1
            maxf = max(maxf, seen[s[r]])

            while (r - l + 1) - maxf > k:
                seen[s[l]] = seen.get(s[l], 0) - 1
                l += 1
            most = max(most, r - l + 1)
        return most


        