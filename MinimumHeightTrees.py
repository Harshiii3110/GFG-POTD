
class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        V = len(adj)

        if V <= 2:
            return list(range(V))

        degree = [len(adj[i]) for i in range(V)]

        queue = []

        for i in range(V):
            if degree[i] == 1:
                queue.append(i)

        front = 0
        remaining = V

        while remaining > 2:
            size = len(queue) - front
            remaining -= size

            for _ in range(size):
                node = queue[front]
                front += 1

                for neighbor in adj[node]:
                    degree[neighbor] -= 1

                    if degree[neighbor] == 1:
                        queue.append(neighbor)

        return queue[front:]
