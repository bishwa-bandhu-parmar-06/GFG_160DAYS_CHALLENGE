# Directed Graph Cycle
# Solved
# Difficulty: MediumAccuracy: 27.88%Submissions: 628K+Points: 4
# Given a directed graph with V vertices, numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[u] contains all vertices reachable from vertex u through a directed edge, check whether the graph contains a cycle.

# Return true if cycle exists, otherwise; return false.

# Note: The graph may have multiple connected components. Self-loops are allowed, but repeated edges are not allowed.

# Examples:

# Input: adj[][] = [[1], [2], [0, 3], []]



# Output: true
# Explanation: The diagram clearly shows a cycle 0 -> 1 -> 2 -> 0.
# Input: adj[][] = [[1, 2], [2], [3], []]


# Output: false
# Explanation: The graph does not contain any cycle.
# Constraints:

# 1 ≤ adj.size() ≤ 105
# 0 ≤ adj[i][j] < adj.size()
# Expected Complexities
# Company Tags
# FlipkartAmazonMicrosoftSamsungMakeMyTripOracleGoldman SachsAdobeBankBazaarRockstandNPCI
# Topic Tags
# Related Interview Experiences
# Related Articles


class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
            from itertools import chain
            # Using topological sorting. If there is a cycle
            # it won't sort/remove all the vertices
            n = len(adj)
            indegree = [0] * n
            for u in chain.from_iterable(adj):
                indegree[u] += 1
            s = [u for u in range(n) if indegree[u] == 0]
            removed_count = 0
            while s:
                u = s.pop()
                removed_count += 1
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        s.append(v)
            return removed_count < n    