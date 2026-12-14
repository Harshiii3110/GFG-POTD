
class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        graph = [[] for _ in range(n)]
        reverse_graph = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            graph[u].append(v)
            reverse_graph[v].append(u)

        visited = [False] * n
        order = []

        # First pass: find finishing order
        for start in range(n):
            if visited[start]:
                continue

            stack = [(start, 0)]
            visited[start] = True

            while stack:
                node, index = stack[-1]

                if index < len(graph[node]):
                    neighbor = graph[node][index]
                    stack[-1] = (node, index + 1)

                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append((neighbor, 0))
                else:
                    order.append(node)
                    stack.pop()

        # Second pass: identify SCCs
        component = [-1] * n
        component_sizes = []

        for start in reversed(order):
            if component[start] != -1:
                continue

            cid = len(component_sizes)
            size = 0
            stack = [start]
            component[start] = cid

            while stack:
                node = stack.pop()
                size += 1

                for neighbor in reverse_graph[node]:
                    if component[neighbor] == -1:
                        component[neighbor] = cid
                        stack.append(neighbor)

            component_sizes.append(size)

        # Calculate outdegree of each SCC
        outdegree = [0] * len(component_sizes)

        for u in range(n):
            for v in graph[u]:
                if component[u] != component[v]:
                    outdegree[component[u]] += 1

        # Find sink SCCs
        sinks = []

        for i in range(len(component_sizes)):
            if outdegree[i] == 0:
                sinks.append(i)

        if len(sinks) == 1:
            return component_sizes[sinks[0]]

        return 0
