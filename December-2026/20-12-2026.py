# Longest Common Substring
# Difficulty: MediumAccuracy: 42.69%Submissions: 363K+Points: 4
# Given two strings s1 and s2, find the length of the longest substring that appears in both strings.

# Note: The comparison is case-sensitive, meaning uppercase and lowercase characters are considered different (e.g., 'A' ≠ 'a').

# Examples:

# Input: s1 = "acbc", s2 = "abc"
# Output: 2
# Explanation: The longest common substring is "bc", which has a length of 2.
# Input: s1 = "YZ", s2 = "yz"
# Output: 0
# Explanation: Comparison is case-sensitive, so 'Y' ≠ 'y' and 'Z' ≠ 'z'. Hence, no common substring exists.
# Input: s1 = "abc", s2 = ""
# Output: 0
# Explanation: Since the second string is empty, no common substring exists.
# Constraints:

# 0 ≤ s1.size(), s2.size() ≤ 5 * 103
# s1 consists only of English alphabets
# s2 consists only of English alphabets
# Expected



class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        n, m = len(s1), len(s2)

        prev = [0] * (m + 1)
        ans = 0

        for i in range(1, n + 1):
            curr = [0] * (m + 1)

            for j in range(1, m + 1):
                if s1[i - 1] == s2[j - 1]:
                    curr[j] = 1 + prev[j - 1]
                    ans = max(ans, curr[j])

            prev = curr

        return ans