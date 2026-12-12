class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        M = 10**5
        return max(
            nums[-1] * nums[-2] * M,
            nums[0] * nums[1] * M,
            nums[0] * nums[-1] * -M
        )