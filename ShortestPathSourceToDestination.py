
import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        pq = [(0, [src])]
        dist = {src: 0}

        while pq:
            d, path = heapq.heappop(pq)
            node = path[-1]

            if d > dist.get(node, float('inf')):
                continue

            if node == dest:
                return path

            for neighbor, weight in adj[node - 1]:
                new_dist = d + weight

                if new_dist <= dist.get(neighbor, float('inf')):
                    dist[neighbor] = new_dist
                    heapq.heappush(pq, (new_dist, path + [neighbor]))

        return [-1]
