class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        MOD = 10**9 + 7
        n = len(adj)

        indegree = [0] * n

        for node in range(n):
            for neighbor in adj[node]:
                indegree[neighbor] += 1

        queue = []

        for i in range(n):
            if indegree[i] == 0:
                queue.append(i)

        dp = [0] * n
        dp[u] = 1

        front = 0

        while front < len(queue):
            node = queue[front]
            front += 1

            for neighbor in adj[node]:
                dp[neighbor] = (dp[neighbor] + dp[node]) % MOD

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return dp[v]
