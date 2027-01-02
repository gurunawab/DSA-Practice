class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        p = [0] + list(accumulate(1 if x == target else -1 for x in nums))
        return sum(p[i] < p[j] for i in range(len(p)) for j in range(i + 1, len(p)))