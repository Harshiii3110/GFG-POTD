
class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        answer = float('inf')

        for start in range(V):
            dist = [-1] * V
            parent = [-1] * V

            queue = [start]
            front = 0
            dist[start] = 0

            while front < len(queue):
                node = queue[front]
                front += 1

                for neighbor in adj[node]:

                    if dist[neighbor] == -1:
                        dist[neighbor] = dist[node] + 1
                        parent[neighbor] = node
                        queue.append(neighbor)

                    elif parent[node] != neighbor:
                        cycle_length = dist[node] + dist[neighbor] + 1
                        answer = min(answer, cycle_length)

        return answer if answer != float('inf') else -1
