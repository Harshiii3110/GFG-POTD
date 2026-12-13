
class Solution:
    def longestCycle(self, adj):
        V = len(adj)
        visited = [False] * V
        answer = -1

        for start in range(V):
            if visited[start]:
                continue

            current = start
            path = []
            position = {}

            while current != -1 and not visited[current]:
                visited[current] = True
                position[current] = len(path)
                path.append(current)

                # Move to the next vertex
                if len(adj[current]) == 0:
                    current = -1
                else:
                    current = adj[current][0]

            # Check whether a cycle exists in the current path
            if current != -1 and current in position:
                cycle_length = len(path) - position[current]
                answer = max(answer, cycle_length)

        return answer
