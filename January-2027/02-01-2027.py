# Subarrays with Max in Range
# Difficulty: MediumAccuracy: 52.5%Submissions: 38K+Points: 4
# Given an integer array arr[] and two integers l and r, find the number of subarrays whose maximum element lies in the range [l, r] (inclusive).

# Examples:

# Input: arr[] = [1, 2, 3, 4, 5], l = 2, r = 5
# Output: 14
# Explanation: Valid subarrays are: [2], [3], [4], [5], [1, 2], [2, 3], [3, 4], [4, 5], [1, 2, 3], [2, 3, 4], [3, 4, 5], [1, 2, 3, 4], [2, 3, 4, 5], [1, 2, 3, 4, 5].
# Input: arr[] = [3, 1, 6, 4], l = 3, r = 6
# Output: 9
# Explanation: Valid subarrays are: [3], [6], [4], [3, 1], [1, 6], [6, 4], [3, 1, 6], [1, 6, 4], [3, 1, 6, 4].
# Input: arr[] = [1, 2, 3, 4], l = 5, r = 7
# Output: 0
# Explanation: There is no subarray where the maximum is at least 5 and at most 7.
# Constraints:

# 1 ≤ arr.size() ≤ 5 * 104
# 1 ≤ arr[i] ≤ 108
# 1 ≤ l ≤ r
# r ≤ 108


class Solution:
    def countSubarrays(self, arr, l, r):
        def at_most(bound):
            total = 0
            streak = 0
            for x in arr:
                if x <= bound:
                    streak += 1
                    total += streak
                else:
                    streak = 0
            return total

        return at_most(r) - at_most(l - 1)