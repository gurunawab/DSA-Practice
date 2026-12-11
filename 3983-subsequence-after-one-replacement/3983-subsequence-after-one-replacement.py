class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        pre, suf = [m] * (n + 1), [-1] * (n + 1)
        pre[0] = -1
        suf[n] = m

        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            pre[i + 1] = j
            if j < m:
                j += 1

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            suf[i] = j
            if j >= 0:
                j -= 1

        return pre[n] < m or any(pre[i] + 1 < suf[i + 1] for i in range(n))