class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        m = r - l + 1
        dp = [1] * m
        
        for _ in range(n - 1):
            dp_next = [0] * m
            curr_sum = 0
            for i in range(m):
                dp_next[i] = curr_sum
                curr_sum = (curr_sum + dp[i]) % MOD
            dp = dp_next[::-1]
            
        return (sum(dp) * 2) % MOD