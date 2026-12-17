class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        L, R = [1] * n, [1] * n
        for i in range(1, n):
            L[i] = L[i - 1] + 1 if i > 1 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] else 2
        for i in range(n - 2, -1, -1):
            R[i] = R[i + 1] + 1 if i < n - 2 and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1] else 2

        ans = max(L)
        for i in range(n):
            if i > 0: ans = max(ans, L[i - 1] + 1)
            if i < n - 1: ans = max(ans, R[i + 1] + 1)
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                l = L[i - 1] if i > 1 and nums[i - 1] - nums[i - 2] == d else 1
                r = R[i + 1] if i < n - 2 and nums[i + 2] - nums[i + 1] == d else 1
                ans = max(ans, l + 1 + r)
        return ans
