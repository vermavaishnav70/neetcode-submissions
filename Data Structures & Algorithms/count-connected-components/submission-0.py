class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n+1)]
        count = 0
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        node = 0
        vis = [0]*n
        def bfs(src):
            q = [src]
            while q:
                node = q.pop(0)
                vis[node] = 1
                for child in graph[node]:
                    if vis[child]:
                        continue
                    vis[child] = 1
                    q.append(child)
        for i in range(n):
            if not vis[i]:
                bfs(i)
                count+=1
        return count


