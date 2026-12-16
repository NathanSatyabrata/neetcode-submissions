class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # char: pos
        seen = {}
        largest = 0
        l = 0

        for r in range(len(s)):
            if s[r] in seen:
                while seen[s[r]] >= l:
                    l += 1
            seen[s[r]] = r
            largest = max(largest, r - l + 1)
        return largest


        