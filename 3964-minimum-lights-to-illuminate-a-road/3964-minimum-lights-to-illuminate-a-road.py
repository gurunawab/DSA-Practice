class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        covered = [False] * n
        run = 0
        for i in range(n):
            run += diff[i]
            covered[i] = run > 0

        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1
                i += 3
        return ans