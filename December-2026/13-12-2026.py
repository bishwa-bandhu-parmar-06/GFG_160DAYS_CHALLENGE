# Longest Cycle in Special Graph
# Solved
# Difficulty: HardAccuracy: 60.34%Submissions: 19K+Points: 8
# Given a directed special graph where each vertex has at most one outgoing edge, find the length of the longest cycle in the graph.  The graph is given as adjacency list adj[][].

# Return -1 if the graph contains no cycle.

# Examples:

# Input: adj[][] = [[5], [0], [4], [1], [6], [6], [3]]

# Output: 5
# Explanation: The longest cycle in the graph is: 0 -> 5 -> 6 -> 3 -> 1 -> 0.The cycle contains 5 distinct vertices, so its length is 5.
# Input: adj[][] = [[1], [2], [3], [0], [1], [4], [2], [6]]

# Output: 4
# Explanation: The longest cycle in the graph is: 0 -> 1 -> 2 -> 3 -> 0. Therefore, the longest cycle has length 4.
# Constraints:

# 1 ≤ adj.size() ≤ 104
# 0 ≤ adj[i][j] < adj.size()
# Each vertex has at most one outgoing edge.



class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        from collections import defaultdict
        ino=defaultdict(int)
        for _,v in enumerate(adj):
            if not v:
                continue
            ino[v[0]]+=1
        lth=len(adj)
        st=set([*range(lth)])
        q=[u for u in range(lth) if ino[u]==0]
        while q:
            u=q.pop()
            st-={u}
            for v in adj[u]:
                ino[v]-=1
                if ino[v]==0:
                    q.append(v)
        if len(st)==0:
            return -1
        seen=set()
        def dfs(u):
            nonlocal adj,seen
            if u in seen:
                return 0
            seen.add(u)
            return dfs(adj[u][0])+1
        ret=0
        for u in st:
            ret=max(ret,dfs(u))
        return ret