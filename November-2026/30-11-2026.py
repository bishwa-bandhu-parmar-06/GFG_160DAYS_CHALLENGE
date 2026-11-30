# Count Paths Between Two Vertices
# Difficulty: MediumAccuracy: 56.57%Submissions: 37K+Points: 4
# Given a Directed Acyclic Graph (DAG) with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[i] contains all vertices reachable from vertex i through a directed edge.

# You are also given two vertices u and v, count the total number of distinct paths from vertex u to vertex v. If no path exists between vertex u and vertex v, return 0.

# Note: Since the number of distinct paths can be very large, return modulo 109 + 7.

# Examples:

# Input: adj[][] = [[1, 2, 4], [3, 4], [4], [2], []], u = 0, v = 4
# Output: 4
# Explanation: 

# There are 4 paths from 0 to 4.
# 0 -> 4
# 0 -> 1 -> 4
# 0 -> 2 -> 4
# 0 -> 1 -> 3 -> 2 -> 4.
# Input: adj[][] = [[1, 3], [2, 3], [3], []], u = 0, v = 3
# Output: 3
# Explanation:

# There are 3 paths from 0 to 3.
# 0 -> 3
# 0 -> 1 -> 3
# 0 -> 1 -> 2 -> 3.
# Constraints:

# 2 ≤ adj.size() ≤ 5 * 104
# 0 ≤ adj[i][j], u, v < adj.size()
# u != v


class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        mod = 10**9 + 7
        n = len(adj)
        dp = [-1] * n

        def solve(u):
            if u == v:
                return 1

            if dp[u] != -1:
                return dp[u]

            res = 0
            for it in adj[u]:
                res = (res + solve(it)) % mod

            dp[u] = res
            return dp[u]

        return solve(u)