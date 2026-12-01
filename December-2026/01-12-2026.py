# Undirected Graph Cycle
# Solved
# Difficulty: MediumAccuracy: 30.13%Submissions: 793K+Points: 4Average Time: 20m
# Given an undirected graph with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[u] contains all vertices adjacent to vertex u, find if the graph contains a cycle.

# Return true if the graph contains a cycle; otherwise, return false.

# Note: The graph may consist of multiple connected components.

# Examples:

# Input: adj[][] = [[1, 2], [0, 2], [0, 1, 3], [2]]
# Output: true
# Explanation: 

# 1 -> 2 -> 0 -> 1 is a cycle.
# Input: adj[][] = [[1], [0, 2], [1, 3], [2]]
# Output: false
# Explanation: 

# No cycle in the graph.
# Constraints:

# 2 ≤ adj.size() ≤ 5 * 104
# 0 ≤ adj[i][j] < adj.size()
# Expected Complexities


class Solution:
	def isCycle(self, adj: list[list[int]]) -> bool:
         n = len(adj)
         visited = [False] * n
         for u in range(n):
             if visited[u]:
                 continue
             s = [(u, u)]
             visited[u] = True
             while s:
                 v, parent_v = s.pop()
                 for w in adj[v]:
                     if w == parent_v:
                         continue
                     if visited[w]:
                         return True
                     visited[w] = True
                     s.append((w, v))
         return False	