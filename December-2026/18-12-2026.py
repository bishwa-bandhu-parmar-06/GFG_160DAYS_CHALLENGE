# Shortest Path from Source to Destination
# Solved
# Difficulty: MediumAccuracy: 50.0%Submissions: 125K+Points: 4Average Time: 20m
# Given an undirected weighted graph with V vertices numbered from 1 to V, represented by an adjacency list adj[][][], where adj[u] contains pairs [v, w] representing an undirected edge between vertices u and v with weight w.

# You are also given two vertices src and dest. Find the shortest path from src to dest.

# If multiple shortest paths exist with the same total weight, return the one whose sequence of vertices is lexicographically smallest.
# If no path exists between src and dest, return {-1}.
# Note: The graph contains only positive-weighted edges.

# Examples:

# Input: adj[][][] = [[[2, 2], [4, 1]], [[1, 2], [5, 5], [3, 4]], [[2, 4], [4, 3], [5, 1]], [[1, 1], [3, 3]], [[2, 5], [3, 1]]], src = 1, dest = 5
# Output: [1, 4, 3, 5]
# Explanation: The shortest path from vertex 1 to vertex 5 is 1 -> 4 -> 3 -> 5 with a total weight of 5.

# Input: adj[][][] = [[[2, 1], [3, 1]], [[1, 1], [4, 1], [5, 2]], [[1, 1], [4, 1]], [[2, 1], [3, 1], [6, 1]], [[2, 2], [6, 1]], [[4, 1], [5, 1]]], src = 1, dest = 6
# Output: [1, 2, 4, 6]
# Explanation: There are two shortest paths from 1 to 6 with total weight 3: 1 -> 2 -> 4 -> 6 and 1 -> 3 -> 4 -> 6. 
# Since [1, 2, 4, 6] is lexicographically smaller, it is returned.

# Input: adj[][][] = [[[2, 4]], [[1, 4], [3, 2]], [[2, 2]], [[5, 1]], [[4, 1]]], src = 1, dest = 5
# Output: [-1]
# Explanation: Since there is no path between vertices 1 and 5, so return [-1].

# Constraints:

# 2 ≤ adj.size() ≤ 5 * 104
# 1 ≤ adj[i][j][0], src, dest ≤ adj.size()
# 1 ≤ adj[i][j][1] ≤ 104
# src != dest



class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        from heapq import heappush, heappop

        INF = float('inf')
        n = len(adj)

        g = [[] for _ in range(n + 1)]

        for i, nbrs in enumerate(adj, start=1):
            for j, w in nbrs:
                if i > j:
                    g[i].append((j, w))
                    g[j].append((i, w))

        dist = [INF] * (n + 1)
        dist[src] = 0
        parent = [[] for _ in range(n + 1)]

        q = [(0, src)]

        while q:
            w0, k = heappop(q)

            if w0 > dist[k]:
                continue

            if k == dest:
                break

            for i, w in g[k]:
                nd = w0 + w

                if dist[i] > nd:
                    dist[i] = nd
                    parent[i] = [k]
                    heappush(q, (nd, i))

                elif dist[i] == nd:
                    parent[i].append(k)

        if dist[dest] == INF:
            return [-1]

        children = [[] for _ in range(n + 1)]
        visited = [False] * (n + 1)

        q = [dest]
        visited[dest] = True

        while q:
            c = q.pop()

            for p in parent[c]:
                children[p].append(c)

                if not visited[p]:
                    visited[p] = True
                    q.append(p)

        path = []
        nxt = src

        while True:
            path.append(nxt)

            if nxt == dest:
                break

            nxt = min(children[nxt])

        return path