# Shortest Cycle
# Solved
# Difficulty: HardAccuracy: 63.09%Submissions: 11K+Points: 8
# Given an undirected graph with V vertices numbered from 0 to V-1, represented by a 2D adjacency list adj[][], where adj[i] contains all vertices adjacent to vertex i.

# Find the length of the shortest cycle in the graph. If the graph does not contain any cycle, return -1.


# Note: A cycle is a path that starts and ends at the same vertex without repeating any edge or vertex (except the start/end vertex). The shortest cycle is the one with the minimum number of edges.

# Examples:

# Input: adj[][] = [[5, 6], [5, 6, 4], [6, 3], [2, 4], [3, 1], [0, 1], [0, 1, 2]]

# Output: 4
# Explanation: Possible cycles are: 
# 0 -> 5 -> 1 -> 6 -> 0 (length = 4)
# 1 -> 4 -> 3 -> 2 -> 6 -> 1 (length = 5)
# The smallest one is 0 -> 5 -> 1 -> 6 -> 0, with length 4. 
# Input: adj[][] = [[5, 6], [2, 4, 5, 6], [1, 6, 3], [2, 4], [1, 3], [0, 1], [0, 1, 2]]

# Output: 3
# Explanation: Possible cycles include:
# 1 -> 2 -> 6 -> 1 (length = 3)
# 1 -> 2 -> 3 -> 4 -> 1 (length = 4)
# 0 -> 5 -> 1 -> 6 -> 0 (length = 4)
# The smallest one is 1 -> 2 -> 6 -> 1, with length 3.
# Constraints:

# 1 ≤ adj.size() ≤ 103
# 0 ≤ adj[i][j] < adj.size()
# The graph does not contain self-loops or parallel edges.


from collections import deque

class Solution:
    def shortCycle(self, adj):
        V = len(adj)
        ans = float('inf')
        
        for start in range(V):
            dist = [-1] * V
            parent = [-1] * V
            
            dist[start] = 0
            q = deque([start])
            
            while q:
                u = q.popleft()
                
                # Pruning: skip deeper nodes if a smaller cycle is already found
                if dist[u] * 2 + 1 >= ans:
                    continue
                    
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        q.append(v)
                    elif parent[u] != v:
                        # Found a cycle when meeting an already visited node
                        ans = min(ans, dist[u] + dist[v] + 1)
                        
        return -1 if ans == float('inf') else ans
