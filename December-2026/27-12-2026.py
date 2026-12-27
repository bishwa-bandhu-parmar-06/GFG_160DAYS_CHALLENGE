# Lexicographically Largest Bitonic Sequence
# Difficulty: EasyAccuracy: 68.69%Submissions: 5K+Points: 2
# Given three integers n, l and r, construct the lexicographically largest bitonic sequence of length n such that every element lies within the range [l, r] (inclusive).

# A bitonic sequence is a sequence that first strictly increases and then strictly decreases, with exactly one peak element.
# Both the strictly increasing and strictly decreasing parts must contain at least two elements each, including the common peak element.
# If no such sequence can be constructed, return [-1].

# Examples:

# Input: n = 5, l = 3, r = 10
# Output: [9, 10, 9, 8, 7]
# Explanation: The sequence strictly increases from 9 to 10 and then strictly decreases from 10 to 7. It is the lexicographically largest valid bitonic sequence of length 5 within the given range.
# Input: n = 7, l = 2, r = 5
# Output: [2, 3, 4, 5, 4, 3, 2]
# Explanation: The sequence strictly increases from 2 to 5 and then strictly decreases from 5 to 2.
# Input: n = 6, l = 1, r = 3
# Output: [-1]
# Explanation: The maximum possible length of a bitonic sequence is 5. Therefore, constructing a sequence of length 6 is not possible.
# Constraints:

# 3 ≤ n ≤ 105
# 1 ≤ l ≤ r
# r ≤ 109



class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
            # code here
            k = r-l+1
            if 2*k-1 < n:
                return [-1]

            # left (include peak) is x elements
            # n-x <= r-l => x >= n-(r-l) => x = max(n-(r-l), 2)
            x = max(n-(r-l), 2)
            left = list(range(r-x+1, r+1))
            right = list(range(r-1, r-(n-x)-1, -1))
            return left+right