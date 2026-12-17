# Graph is Tree or Not
# Difficulty: MediumAccuracy: 54.18%Submissions: 55K+Points: 4Average Time: 20m
# Given an undirected graph with V vertices numbered from 0 to V - 1 and an edge list edges[][], where each edge is represented as [u, v], indicating an edge between vertices u and v, check whether the graph is a tree.

# Return true if the graph is a tree; otherwise, return false.

# Note: The input graph can have self-loops and multiple edges.

# Examples:

# Input: V = 4, edges = [[0, 1], [0, 2], [1, 2], [2, 3]]
 
# Output: false
# Explanation: The graph contains a cycle, therefore it is not a tree.
# Input: V = 4, edges = [[0, 1], [1, 2], [2, 3]]
 
# Output: true
# Explanation: Every node is connected and the graph has no cycles, so it is a tree.
# Constraints:

# 1 ≤ V ≤ 105
# 0 ≤ edges.size() ≤ 105
# 0 ≤ edges[i][j] < V
# edges[i].size() = 2



def isTree(self, V: int, edges: list[list[int]]) -> bool:
        parent = list(range(V))
        rank = [0] * V

        def find(u: int):
            if parent[u] != u:
                parent[u] = find(parent[u])
            return parent[u]

        def union(u: int, v: int) -> bool:
            u, v = find(u), find(v)
            if u == v:
                return False
            ru, rv = rank[u], rank[v]
            if ru >= rv:
                parent[v] = u
                if ru == rv:
                    rank[u] += 1
            else:
                parent[u] = v
            return True

        for u, v in edges:
            if not union(u, v):
                return False
        root = find(parent[0])
        return all(find(p) == root for p in parent)