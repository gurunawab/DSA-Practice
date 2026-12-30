class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)

        for s, cnt in counts.items():
            if cnt == 1:
                k -= 1
            
            if k == 0:
                return s
        
        if k > 0:
            return ""