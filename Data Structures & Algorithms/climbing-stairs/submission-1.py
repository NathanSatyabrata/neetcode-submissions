class Solution:
    def climbStairs(self, n: int) -> int:
        mem = [None] * (n + 1)
        def climb(n):
            if n <= 2:
                return n
            elif mem[n] is not None:
                return mem[n]
            else:
                res = climb(n - 2) + climb(n - 1)
                mem[n] = res
                return res

        return climb(n)
        