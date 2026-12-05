class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        return next((i for i in range(len(s)) if s[i] == s[~i]), -1)