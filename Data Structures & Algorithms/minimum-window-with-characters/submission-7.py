class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        t_values = {}
        for i in range(len(t)):
            t_values[t[i]] = 1 + t_values.get(t[i], 0)
        
        l = 0
        need = len(t_values)
        have = 0
        s_values = {}
        bestL = len(s) + 1
        optimal_l = 0
        optimal_r = 0

        for r in range(len(s)):
            s_values[s[r]] = 1 + s_values.get(s[r], 0)
            if s[r] in t_values and s_values[s[r]] == t_values[s[r]]:
                have += 1
            # valid window
            while need == have:
                length = r - l + 1
                if length < bestL:
                    bestL = length
                    optimal_l = l
                    optimal_r = r + 1
                s_values[s[l]] -= 1
                if s[l] in t_values and s_values[s[l]] < t_values[s[l]]:
                    have -= 1
                l+=1
        if bestL == len(s) + 1:
            return ""
        else:
            return s[optimal_l:optimal_r]


        