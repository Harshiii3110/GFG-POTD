
import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        INF = float('inf')
        answer = INF

        for u in range(V):
            for v, w in adj[u]:
                if u >= v:
                    continue

                dist = [INF] * V
                dist[u] = 0
                pq = [(0, u)]

                while pq:
                    cost, node = heapq.heappop(pq)

                    if cost > dist[node]:
                        continue

                    for neighbor, weight in adj[node]:

                        # Exclude the selected undirected edge
                        if ((node == u and neighbor == v and weight == w) or
                            (node == v and neighbor == u and weight == w)):
                            continue

                        new_cost = cost + weight

                        if new_cost < dist[neighbor]:
                            dist[neighbor] = new_cost
                            heapq.heappush(pq, (new_cost, neighbor))

                if dist[v] != INF:
                    answer = min(answer, dist[v] + w)

        return answer if answer != INF else -1
