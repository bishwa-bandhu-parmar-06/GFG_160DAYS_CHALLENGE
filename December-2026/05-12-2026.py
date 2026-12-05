# Count Strongly Connected Components
# Difficulty: MediumAccuracy: 50.61%Submissions: 144K+Points: 4Average Time: 20m
# Given a directed graph with V vertices labeled from 0 to V - 1, represented by an adjacency list adj[][], find the number of strongly connected components (SCCs) in the graph.

# A strongly connected component is a maximal set of vertices in which every vertex is reachable from every other vertex in the same set.

# Examples:

# Input: adj[][] = [[1], [2], [0, 3], [4], [3, 5], []]
# Output: 3
# Explanation: The strongly connected components are: {0, 1, 2}, {3, 4} and {5}. Therefore, the total number of SCCs is 3.
 
# Input: adj[][] = [[1], [2], [0]]
# Output: 1
# Explanation: All of the nodes are connected to each other. So, there's only one SCC.

# Constraints:

# 1 ≤ adj.size() ≤ 105
# 0 ≤ adj[i][j] < adj.size()
# Expected


class Solution:

    def countSCC(self, adj):

        V = len(adj)

        # Step 1: Find finishing order using iterative DFS
        vis = [False] * V
        stack = []

        for i in range(V):

            if not vis[i]:

                dfs_stack = [(i, 0)]
                vis[i] = True

                while dfs_stack:

                    node, index = dfs_stack[-1]

                    if index == len(adj[node]):
                        stack.append(node)
                        dfs_stack.pop()
                        continue

                    neighbor = adj[node][index]

                    dfs_stack[-1] = (node, index + 1)

                    if not vis[neighbor]:
                        vis[neighbor] = True
                        dfs_stack.append((neighbor, 0))

        # Step 2: Create transpose graph
        adjT = [[] for _ in range(V)]

        for node in range(V):
            for neighbor in adj[node]:
                adjT[neighbor].append(node)

        # Step 3: Count SCCs using transpose graph
        vis = [False] * V
        scc_count = 0

        while stack:

            node = stack.pop()

            if not vis[node]:

                scc_count += 1

                dfs_stack = [node]
                vis[node] = True

                while dfs_stack:

                    curr = dfs_stack.pop()

                    for neighbor in adjT[curr]:

                        if not vis[neighbor]:
                            vis[neighbor] = True
                            dfs_stack.append(neighbor)

        return scc_count