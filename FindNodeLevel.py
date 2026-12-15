
class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        V = len(adj)
        dist = [-1] * V

        queue = [0]
        front = 0
        dist[0] = 0

        while front < len(queue):
            node = queue[front]
            front += 1

            if node == x:
                return dist[node]

            for neighbor in adj[node]:
                if dist[neighbor] == -1:
                    dist[neighbor] = dist[node] + 1
                    queue.append(neighbor)

        return -1
