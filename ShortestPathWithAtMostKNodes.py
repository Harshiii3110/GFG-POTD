class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # code here
        INF = float('inf')

        dist = [INF] * V
        dist[src] = 0

        for _ in range(k + 1):
            temp = dist[:]

            for u, v, w in edges:
                if dist[u] != INF:
                    temp[v] = min(temp[v], dist[u] + w)

            dist = temp

        if dist[dst] == INF:
            return -1

        return dist[dst]
