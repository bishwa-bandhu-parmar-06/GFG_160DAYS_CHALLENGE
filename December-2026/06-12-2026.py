# Ancestor Nodes in DAG
# Difficulty: MediumAccuracy: 67.31%Submissions: 1K+Points: 4
# Given a Directed Acyclic Graph (DAG) with V vertices numbered from 0 to V - 1, represented as an adjacency list adj[][], where adj[u] contains all vertices directly reachable from vertex u.

# Return a 2D array containing all ancestors of each vertex, sorted in ascending order.

# A vertex u is considered an ancestor of vertex v if there exists a directed path from u to v in the graph.

# Examples:

# Input: adj[][] = [[4], [2], [], [], [1, 3]]

# Output: [[], [0, 4], [0, 1, 4], [0, 4], [0]]
# Explanation: 
# There is no ancestor of 0.
# Ancestors of 1 are 0, 4.
# Ancestors of 2 are 0, 1, 4.
# Ancestors of 3 are 0, 4.
# Ancestors of 4 is 0.
# Input: adj[][] = [[1, 2], [2], [3], []]

# Output: [[], [0], [0, 1], [0, 1, 2]]
# Explanation:
# There is no ancestor of 0.
# Ancestors of 1 is 0.
# Ancestors of 2 are 0, 1.
# Ancestors of 3 are 0, 1, 2.
# Constraints:

# 1 ≤ adj.size() ≤ 103
# 0 ≤ adj[i][j] < adj.size()


class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        n = len(adj)
        indegree = [0] * n
        for u in range(n):
            for v in adj[u]:
                indegree[v] += 1
        ans = [set() for _ in range(n)]
        s = [u for u in range(n) if indegree[u] == 0]
        while s:
            u = s.pop()
            for v in adj[u]:
                ans[v].update(ans[u])
                ans[v].add(u)
                indegree[v] -= 1
                if indegree[v] == 0:
                    s.append(v)
        return [sorted(arr) for arr in ans]
