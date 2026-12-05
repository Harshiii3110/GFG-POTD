class Solution:
    def countSCC(self, adj):
        # code here
        V = len(adj)

        visited = [False] * V
        stack = []

        # Step 1: DFS and store finishing order
        for start in range(V):
            if not visited[start]:
                dfs_stack = [(start, 0)]
                visited[start] = True

                while dfs_stack:
                    node, index = dfs_stack[-1]

                    if index < len(adj[node]):
                        neighbor = adj[node][index]
                        dfs_stack[-1] = (node, index + 1)

                        if not visited[neighbor]:
                            visited[neighbor] = True
                            dfs_stack.append((neighbor, 0))
                    else:
                        stack.append(node)
                        dfs_stack.pop()

        # Step 2: Create transpose graph
        transpose = [[] for _ in range(V)]

        for node in range(V):
            for neighbor in adj[node]:
                transpose[neighbor].append(node)

        # Step 3: DFS on transpose graph
        visited = [False] * V
        count = 0

        while stack:
            node = stack.pop()

            if not visited[node]:
                count += 1

                dfs_stack = [node]
                visited[node] = True

                while dfs_stack:
                    current = dfs_stack.pop()

                    for neighbor in transpose[current]:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            dfs_stack.append(neighbor)

        return count
