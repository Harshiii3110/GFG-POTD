
class Solution:
    def diameter(self, adj: list) -> int:
        V = len(adj)

        def bfs(start):
            dist = [-1] * V
            queue = [start]
            front = 0
            dist[start] = 0

            farthest = start

            while front < len(queue):
                node = queue[front]
                front += 1

                for neighbor in adj[node]:
                    if dist[neighbor] == -1:
                        dist[neighbor] = dist[node] + 1
                        queue.append(neighbor)

                        if dist[neighbor] > dist[farthest]:
                            farthest = neighbor

            return farthest, dist[farthest]

        farthest, _ = bfs(0)
        _, diameter = bfs(farthest)

        return diameter
