class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        unique = {}
        l = 0
        largest = 0

        for r in range(len(s)):
            unique[s[r]] = unique.get(s[r], 0) + 1

            string = s[l:r+1]
            replacements = len(string) - max(unique.values())

            if (replacements <= k):
                largest = max(largest, r - l + 1)
            else:
                unique[s[l]] = unique.get(s[l], 0) - 1
                l += 1

        return largest
        