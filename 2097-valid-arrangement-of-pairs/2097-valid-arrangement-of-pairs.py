from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        deg = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = next((u for u, d in deg.items() if d == 1), pairs[0][0])

        path = []
        stack = [start]
        while stack:
            while adj[stack[-1]]:
                stack.append(adj[stack[-1]].pop())
            path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]