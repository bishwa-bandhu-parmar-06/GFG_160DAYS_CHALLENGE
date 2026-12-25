# Nth Term of Product Sequence
# Difficulty: MediumAccuracy: 63.21%Submissions: 1K+Points: 4
# Given an integer n and an array arr[] of size k, representing the first k terms of a sequence, find the term F(n). Each subsequent term is defined as the product of the previous k terms.

# The sequence is defined as follows:

# F(i) = arr[i], for 0 ≤ i < k.
# F(i) = F(i - 1) × F(i - 2) × ... × F(i - k), for i ≥ k.
# Here, F(i) represents the term at index i. Since the answer can be very large, return it modulo 109 + 7.

# Note: The sequence follows zero-based indexing.

# Examples:
# Input: n = 5, arr[] = [1, 2]
# Output: 32
# Explanation: Each term is the product of the previous two terms. The sequence is [1, 2, 2, 4, 8, 32]. Therefore, F5 = 32.
# Input: n = 5, arr[] = [1, 2, 3]
# Output: 648
# Explanation: Each term is the product of the previous three terms. The sequence is [1, 2, 3, 6, 36, 648]. Therefore, F5 = 648.
# Input: n = 7, arr[] = [2, 3]
# Output: 408146688
# Explanation: The sequence is [2, 3, 6, 18, 108, 1944, 209952, 408146688]. Therefore, F7 = 408146688.
# Constraints:

# 2 ≤ n, arr.size() ≤ 105
# 1 ≤ arr[i] ≤ 109
# n ≥ arr.size()



class Solution:
    MOD = 1000000007

    def findNthTerm(self, n: int, arr: list[int]) -> int:
        k = len(arr)
        dp = [0] * (n + 1)

        # 1. Store the first k terms and compute F(k)
        prod = 1
        for i in range(k):
            dp[i] = arr[i] % self.MOD
            prod = (prod * dp[i]) % self.MOD

        dp[k] = prod

        # 2. Compute F(k + 1) to F(n)
        for i in range(k + 1, n + 1):
            prev_sq = (dp[i - 1] * dp[i - 1]) % self.MOD
            inv_oldest = pow(dp[i - k - 1], self.MOD - 2, self.MOD)

            dp[i] = (prev_sq * inv_oldest) % self.MOD

        return dp[n]