class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        left = [1] * n
        right = [1] * n
        
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
                
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
                
        ans = max(max(left), max(right) + 1) if max(right) < n else n
        
        for i in range(1, n - 1):
            # Replace nums[i] to bridge left[i-1] and right[i+1]
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
            # Replace nums[i] at the end of left or start of right
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
            
        return min(n, ans)
