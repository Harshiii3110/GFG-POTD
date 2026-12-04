class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        V = len(adj)
        state = [0] * V

        for start in range(V):
            if state[start] != 0:
                continue

            stack = [(start, 0)]
            state[start] = 1

            while stack:
                node, index = stack[-1]

                if index == len(adj[node]):
                    state[node] = 2
                    stack.pop()
                    continue

                neighbor = adj[node][index]
                stack[-1] = (node, index + 1)

                if state[neighbor] == 1:
                    return True

                if state[neighbor] == 0:
                    state[neighbor] = 1
                    stack.append((neighbor, 0))

        return False
