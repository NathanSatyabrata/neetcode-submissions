class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = s.lower()
        l = 0
        r = len(new_s) - 1
        print(new_s[0].isalnum())

        while l < r:
            while l < len(s) and not new_s[l].isalnum():
                l += 1
            
            while r > 0 and not new_s[r].isalnum():
                r -= 1

            if l < r and new_s[l] != new_s[r]:
                return False
            l += 1
            r -= 1
        return True
        