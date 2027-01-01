# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        hi = n
        while low <= hi:
            version = (low + hi) // 2
            if isBadVersion(version):
                hi = version - 1
            else:
                low = version + 1
        return low