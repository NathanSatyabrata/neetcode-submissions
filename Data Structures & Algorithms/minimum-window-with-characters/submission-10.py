class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        need = 0
        have = 0
        t_vals = {}
        ans = ""

        for i in range(len(t)):
            need += 1
            t_vals[t[i]] = t_vals.get(t[i], 0) + 1

        res = len(s)
        l = 0
        s_vals = {}

        for r in range(len(s)):
            s_vals[s[r]] = s_vals.get(s[r], 0) + 1
            if s[r] in t_vals and s_vals[s[r]] <= t_vals[s[r]]:
                have += 1

            if need == have:
                while need == have:
                    s_vals[s[l]] -= 1
                    if s[l] in t_vals and s_vals[s[l]] < t_vals[s[l]]:
                        have -= 1
                    
                    if r - l + 1 <= res:
                        res = r - l + 1
                        ans = s[l:r + 1]
                    l += 1
        return ans



        