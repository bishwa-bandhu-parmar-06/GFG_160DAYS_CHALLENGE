# Reachable Rooms
# Difficulty: HardAccuracy: 45.58%Submissions: 9K+Points: 8Average Time: 30m
# Given a directed graph with n rooms and unidirectional gates represented by a 2D array gates[][], where each gate connects one room to another, find the number of rooms that are reachable from all other rooms.

# A room is considered reachable from another room if there exists a direct gate or a path consisting of one or more gates connecting them.

# Return the total number of rooms that can be reached from every other room.

# Examples:

# Input: n = 5, gates[][] = [[1, 2], [2, 3], [3, 4], [4, 3], [5, 4]]
# Output: 2
# Explanation: Vertices 3 and 4 are reachable from all rooms.
 
# Rooms 3 and 4 form a cycle, so each of them is reachable from the other. Also, rooms 1, 2, and 5 can reach this group of rooms. 
# Input: n = 2, gates[][] = [[1, 2]]
# Output: 1
# Explanation: There is a directed gate from room 1 to room 2. Therefore, room 2 is reachable from every other room, whereas room 1 is not reachable from room 2. Hence, the answer is 1.
# Constraints:

# 2 ≤ n ≤ 2 * 104
# 1 ≤ gates.size() ≤ 2 * 105
# 1 ≤ gates[i][j] ≤ n
# gates[i].size() = 2


from collections import defaultdict

class Solution:
    def reachableRooms(self, N, V):
        graph = defaultdict(list)
        reverse_graph = defaultdict(list)

        for u, v in V:
            graph[u].append(v)
            reverse_graph[v].append(u)

        # Step 1: Iterative DFS to get finishing order
        visited = [False] * (N + 1)
        order = []

        for i in range(1, N + 1):
            if not visited[i]:
                stack = [(i, False)]
                while stack:
                    u, processed = stack.pop()
                    if processed:
                        order.append(u)
                        continue
                    if visited[u]:
                        continue
                    visited[u] = True
                    stack.append((u, True))
                    for v in graph[u]:
                        if not visited[v]:
                            stack.append((v, False))

        # Step 2: Iterative DFS on reverse graph to find SCCs
        visited = [False] * (N + 1)
        scc_id = [0] * (N + 1)
        current_scc = 0
        scc_size = defaultdict(int)

        for u in reversed(order):
            if not visited[u]:
                current_scc += 1
                stack = [u]
                visited[u] = True
                while stack:
                    curr = stack.pop()
                    scc_id[curr] = current_scc
                    scc_size[current_scc] += 1
                    for v in reverse_graph[curr]:
                        if not visited[v]:
                            visited[v] = True
                            stack.append(v)

        # Step 3: Check out-degrees of SCCs in the condensed DAG
        out_deg = [0] * (current_scc + 1)
        for u in range(1, N + 1):
            for v in graph[u]:
                if scc_id[u] != scc_id[v]:
                    out_deg[scc_id[u]] += 1

        # Step 4: Find sink SCCs (zero out-degree)
        sink_sccs = [i for i in range(1, current_scc + 1) if out_deg[i] == 0]

        if len(sink_sccs) != 1:
            return 0

        return scc_size[sink_sccs[0]]
