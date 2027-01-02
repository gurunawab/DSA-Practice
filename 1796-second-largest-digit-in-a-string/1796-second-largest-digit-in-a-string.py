class Solution:
    def secondHighest(self, s: str) -> int:
        return ([-1, -1] + sorted({int(c) for c in s if c.isdigit()}))[-2]