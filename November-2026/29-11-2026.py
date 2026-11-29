# Minimum Edges Between Two Vertices
# Difficulty: EasyAccuracy: 55.25%Submissions: 3K+Points: 2
# Given an undirected graph represented by an adjacency list adj[][] and two vertices u and v, find the minimum number of edges in a path from vertex u to vertex v.

# If no path exists between the two vertices, return -1.

# Examples:

# Input: adj[][] = [[1], [0, 2], [1, 3], [2, 4, 5], [3, 5], [4, 3]], u = 2, v = 5

# Output: 2
# Explanation: The path between vertex 2 and vertex 5: 2 -> 3 -> 5, has 2 edges.
# Input: adj[][] = [[2, 3], [2], [1, 0], [0], [5], [4]], u = 1, v = 5

# Output: -1
# Explanation: There is no path between the two vertices.
# Constraints:

# 2 ≤ adj.size() ≤ 105
# 0 ≤ adj[i][j], u, v < adj.size()
# u != v



class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
            from collections import deque

            if u == v:
                return 0
            n = len(adj)
            visited = [False] * n
            visited[u] = True
            q = deque([u])
            for steps in range(1, n):
                for _ in range(len(q)):
                    a = q.popleft()
                    for b in adj[a]:
                        if visited[b]:
                            continue
                        visited[b] = True
                        if b == v:
                            return steps
                        q.append(b)
            return -1