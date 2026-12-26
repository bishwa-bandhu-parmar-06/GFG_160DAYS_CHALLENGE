# Minimum Deques to Sort Array
# Difficulty: MediumAccuracy: 71.01%Submissions: 2K+Points: 4
# Given an array arr[] of distinct integers, find the minimum number of deques required to arrange the elements in increasing order.

# Process the elements from left to right.
# Each element must be inserted at either the front or the back of any existing deque, or into a new empty deque.
# Once inserted, an element cannot be moved or removed.
# After processing all elements, each deque must contain its elements in increasing order.
# The deques can be arranged in some order such that concatenating them gives the sorted array.
# Examples:

# Input: arr[] = [3, 6, 0, 9, 5, 4]
# Output: 2
# Explanation: After inserting 3, 6, 0, 9, deque holds [0, 3, 6, 9], and 5 cannot be inserted at either end while maintaining the increasing order. Hence, one deque is not enough. The elements can be arranged into two deques: [0, 3] and [4, 5, 6, 9]. Concatenating them forms a sorted array. Hence, the minimum number of deques required is 2.
# Input: arr[] = [50, 45, 55, 60, 65, 40, 70, 35, 30, 75]
# Output: 1
# Explanation: All elements can be inserted into a single deque to obtain [30, 35, 40, 45, 50, 55, 60, 65, 70, 75]. Hence, only one deque is required.
# Constraints:

# 1 ≤ arr.size() ≤ 105
# 0 ≤ arr[i] ≤ 109
# All elements of arr are distinct.


class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        sorted_arr = sorted(arr)
        pos = {x: i for i, x in enumerate(arr)}
        t = [pos[x] for x in sorted_arr]
        left = [-1] * n
        right = [n] * n
        stack = []
        for i in range(n):
            while stack and t[stack[-1]] > t[i]:
                stack.pop()
            if stack:
                left[i] = stack[-1]
            stack.append(i)
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and t[stack[-1]] > t[i]:
                stack.pop()
            if stack:
                right[i] = stack[-1]
            stack.append(i)
        intervals = []
        for i in range(n):
            if left[i] != -1 and right[i] != n:
                intervals.append((left[i], right[i] - 1))
        intervals.sort(key=lambda x: x[1])
        cuts = 0
        last_cut = -1

        for l, r in intervals:
            if last_cut < l:
                last_cut = r
                cuts += 1

        return cuts + 1