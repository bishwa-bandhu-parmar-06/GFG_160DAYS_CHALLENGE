# Minimize the Heights
# Solved
# Difficulty: MediumAccuracy: 15.06%Submissions: 898K+Points: 4Average Time: 25m
# Given an array arr[] representing the heights of n towers and a positive integer k. For each tower, perform exactly one of the following operations exactly once:

# Increase its height by k, or
# Decrease its height by k.
# After performing the operation on every tower, the height of any tower must not become negative.

# Return the minimum possible difference between the heights of the tallest and the shortest towers after modifying all the towers.

# Examples :

# Input: k = 2, arr[] = [1, 5, 8, 10]
# Output: 5
# Explanation: The array can be modified as [1+k, 5-k, 8-k, 10-k] = [3, 3, 6, 8]. The difference between the largest and the smallest is 8-3 = 5.
# Input: k = 3, arr[] = [3, 9, 12, 16, 20]
# Output: 11
# Explanation: The array can be modified as [3+k, 9+k, 12-k, 16-k, 20-k] = [6, 12, 9, 13, 17]. The difference between the largest and the smallest is 17-6 = 11. 
# Constraints:

# 1 ≤ k, arr[i] ≤ 107
# 1 ≤ arr.size() ≤ 105



class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
            arr.sort()
            max_diff = arr[-1] - arr[0]
            if max_diff <= k:
                return max_diff
            lowest = arr[0] + k
            highest = arr[-1] - k
            i = 0
            while arr[i + 1] < k:
                i += 1
            for i in range(i, len(arr) - 1):
                low = min(lowest, arr[i + 1] - k)
                high = max(highest, arr[i] + k)
                if (diff := high - low) < max_diff:
                    max_diff = diff
            return max_diff