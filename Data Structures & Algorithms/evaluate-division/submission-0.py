class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        for i, (s, d) in enumerate(equations):
            adj[s].append((d, values[i]))
            adj[d].append((s, 1 / values[i]))
        
        def bfs(src, target):
            if src not in adj or target not in adj:
                return -1
            q, vis = deque(), set()
            q.append([src, 1])
            while q:
                node, weight = q.popleft()
                if node == target:
                    return weight
                for nei, w in adj[node]:
                    if nei not in vis:
                        q.append([nei, weight * w])
                        vis.add(nei)
            return -1

        res = []
        for q in queries:
            res.append(bfs(q[0], q[1]))
        return res