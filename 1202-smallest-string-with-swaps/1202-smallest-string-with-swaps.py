class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        p = list(range(len(s)))
        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        
        for a, b in pairs:
            p[find(a)] = find(b)
            
        groups = defaultdict(list)
        for i, ch in enumerate(s):
            groups[find(i)].append(ch)
            
        for g in groups.values():
            g.sort(reverse=True)
            
        return "".join(groups[find(i)].pop() for i in range(len(s)))