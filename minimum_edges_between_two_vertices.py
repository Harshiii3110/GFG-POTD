class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        n = len(adj)

        visited = [False] * n
        distance = [-1] * n

        queue = deque([u])
        visited[u] = True
        distance[u] = 0

        while queue:
            node = queue.popleft()

            if node == v:
                return distance[node]

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    distance[neighbor] = distance[node] + 1
                    queue.append(neighbor)

        return -1
