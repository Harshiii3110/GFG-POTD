
class Solution:
    def isEulerCircuit(self, adj):
        V = len(adj)
        odd = 0
        start = -1

        for i in range(V):
            if len(adj[i]) % 2 != 0:
                odd += 1

            if len(adj[i]) > 0:
                start = i

        if odd != 0 and odd != 2:
            return 0

        if start == -1:
            return 2

        visited = [False] * V
        queue = [start]
        front = 0
        visited[start] = True

        while front < len(queue):
            node = queue[front]
            front += 1

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        for i in range(V):
            if len(adj[i]) > 0 and not visited[i]:
                return 0

        return 2 if odd == 0 else 1
