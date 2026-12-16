# Euler Circuit and Path
# Difficulty: MediumAccuracy: 50.89%Submissions: 117K+Points: 4Average Time: 25m
# An Eulerian Path is a path in a graph that visits every edge exactly once. An Eulerian Circuit is an Eulerian Path that starts and ends at the same vertex.

# Given an undirected graph represented by an adjacency list adj[][], where adj[i] contains all vertices connected to vertex i by an edge, determine whether the graph contains an Eulerian Path or an Eulerian Circuit.

# Return 2 if the graph contains an Eulerian Circuit.
# Return 1 if the graph contains an Eulerian Path but not an Eulerian Circuit.
# Return 0 if the graph contains neither.
# Examples

# Input: adj[][] = [[1, 2], [0, 2], [0, 1]]

# Output: 2
# Explanation: Following is an eulerian circuit in the mentioned graph: 1 -> 2 -> 0 -> 1
# Input: adj[][] = [[1, 2], [0], [0]]

# Output: 1
# Explanation: Following is an eulerian path in the mentioned graph: 1 -> 0 -> 2
# Constraints:

# 1 ≤ adj.size() ≤ 105
# 0 ≤ adj[i][j] < adj.size()



class Solution:
	def isEulerCircuit(self, adj):
		# code here
		n = len(adj)
		parent = list(range(n))
		def find(i):
		    if i != parent[i]:
		        parent[i] = find(parent[i])
	        return parent[i]

	    degree = [0]*n
	    for i, nbrs in enumerate(adj):
	        for j in nbrs:
	            if i > j:
	                degree[i] += 1
	                degree[j] += 1
	                r1 = find(i)
	                r2 = find(j)
	                parent[r1] = r2 

        roots = {find(i) for i in range(n) if degree[i] > 0}
        if len(roots) > 1: # disconnected graph and they are not isolated
            return 0
        odds = sum(1 for c in degree if c&1 != 0)
        if odds == 0:
            return 2 
        if odds == 2:
            return 1
        return 0