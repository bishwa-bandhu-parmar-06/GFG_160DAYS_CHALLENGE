# Graph Diameter
# Solved
# Difficulty: MediumAccuracy: 61.59%Submissions: 11K+Points: 4
# Given an undirected connected graph with V vertices numbered from 0 to V - 1, represented as an adjacency list adj[][], where adj[u] contains all vertices directly connected to vertex u.

# Find the diameter of the graph. Diameter of a graph is the number of edges in the longest path between any two vertices in the graph.

# Note: The graph does not contain any cycles.

# Examples:

# Input: adj[][] = [[1, 4], [0, 3, 2], [1, 5], [1], [0], [2]]
    
# Output: 4
# Explanation: The longest path in the graph is from vertices 4 to vertices 5 (4 -> 0 -> 1 -> 2 -> 5).
# Input: adj[][] = [[2, 4, 3], [3, 6], [0], [0, 1, 5], [0], [3], [1]]
    
# Output: 4
# Explanation: The longest path in the graph is from vertices 2 to vertices 6 (2 -> 0 -> 3 -> 1 -> 6).
# Constraints:

# 2 ≤ adj.size() ≤ 105
# 0 ≤ adj[i][j] < adj.size()


class Solution:
    def diameter(self, adj: list) -> int:
        
        def dfs(u, parent, d):
            furthest = (d, u)
            for nbr in adj[u]:
                if nbr != parent:
                    c = dfs(nbr, u, d+1)
                    furthest = max(furthest, c)
            
            return furthest
        _, c = dfs(0, -1, 0)
        r,  _ = dfs(c, -1, 0)

        return r