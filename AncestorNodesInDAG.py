
class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        ancestors = [set() for _ in range(V)]

        for start in range(V):
            visited = [False] * V
            stack = [start]
            visited[start] = True

            while stack:
                node = stack.pop()

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        ancestors[neighbor].add(start)
                        stack.append(neighbor)

        return [sorted(list(s)) for s in ancestors]
