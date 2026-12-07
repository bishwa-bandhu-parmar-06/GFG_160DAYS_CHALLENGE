# Shortest Path with at most k Nodes
# Difficulty: MediumAccuracy: 49.99%Submissions: 57K+Points: 4Average Time: 30m
# Given a weighted directed graph of V vertices numbered from 0 to V - 1, represented by a 2D array edges[][], where each element edges[i] = {u, v, w} denotes a directed edge from vertex u to vertex v with cost w, along with three integers src, dst, and k.

# Find the minimum cost to travel from src to dst using at most k intermediate nodes. If no such path exists, return -1.

# Note: Since the graph is directed, the cost from vertex u to vertex v may differ from the cost from vertex v to vertex u.

# Examples:

# Input: V = 6, edges[][] = [[0, 1, 10], [1, 2, 20], [1, 3, 10], [2, 5, 30], [3, 4, 10], [4, 5, 10]], src = 0, dst = 5, k = 2
# Output: 60
# Explanation: Route marked with a red arrow takes cost = 10 + 10 + 10 + 10 = 40 using three nodes. Route marked with green arrow takes cost = 10 + 20 + 30 = 60 using two nodes. Since there can be at most 2 nodes, the answer will be 60.
             
# Input: V = 3, edges[][] = [[0, 1, 10], [0, 2, 50], [1, 2, 10]], src = 0, dst = 2, k = 1
# Output: 20
# Explanation: Since k is 1, the the green-colored path can be taken with a minimum cost of 20.
                   
# Constraints:

# 1 ≤ V ≤ 100
# 0 ≤ edges.size() ≤ 104
# 0 ≤ src, dst, k < V
# 0 ≤ u, v < V
# 1 ≤ w ≤ 104
# Expected Complexities
# Topic Tags



from heapq import heappush,heappop
from collections import defaultdict
class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        adjList=defaultdict(list)
        for u,v,w in edges: adjList[u].append([v,w])
        heap=[(0,0,src)] #(stops,distance,currNode)
        costs=[float('inf') for _ in range(V)]
        costs[src]=0
        while heap:
            stops,distance,currNode=heappop(heap)
            for nextNode,cost in adjList[currNode]:
                costVisitingNextNode=distance+cost
                if costs[nextNode]<=costVisitingNextNode: continue #already visiting with less cost and stops
                if (stops+1)>k+1: continue #can't use this as res as stops are greator than k
                costs[nextNode]=costVisitingNextNode
                heappush(heap,(stops+1,costVisitingNextNode,nextNode))
                #we should not check if it's the target node (we might reach again with less cost(more steps but less than k))
        res=costs[dst]
        return res if res!=float('inf') else -1