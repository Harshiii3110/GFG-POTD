
class Solution:
    def isCycle(self, adj: list) -> bool:
        V = len(adj)
        visited = [False] * V

        for i in range(V):
            if not visited[i]:
                stack = [(i, -1)]
                visited[i] = True

                while stack:
                    node, parent = stack.pop()

                    for neighbor in adj[node]:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            stack.append((neighbor, node))

                        elif neighbor != parent:
                            return True

        return False
