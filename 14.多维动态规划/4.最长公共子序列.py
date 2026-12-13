"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最长公共子序列（1143. Longest Common Subsequence）
Link: https://leetcode.cn/problems/longest-common-subsequence/
Tags: String, Dynamic Programming, Two-dimensional DP
Approach: 二维动态规划（自底向上）
    1. 状态定义：
       dp[i][j] 表示 text1[:i] 和 text2[:j] 的最长公共子序列长度。

    2. 状态转移：
       若 text1[i - 1] == text2[j - 1]：
           dp[i][j] = dp[i - 1][j - 1] + 1
       否则：
           dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    3. 边界条件：
       dp[0][j] = dp[i][0] = 0

    4. 遍历顺序：
       从上到下、从左到右。

    5. 最终结果：
       dp[m][n]

Time Complexity: O(mn)
Space Complexity: O(mn)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """二维dp"""
        m, n = len(text1), len(text2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1

                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[-1][-1]

    def solve(self) -> None:
        text1 = "abcde"
        text2 = "ace"
        print(self.longestCommonSubsequence(text1, text2))

        text1 = "abc"
        text2 = "abc"
        print(self.longestCommonSubsequence(text1, text2))

        text1 = "abc"
        text2 = "def"
        print(self.longestCommonSubsequence(text1, text2))

        text1 = "intention"
        text2 = "exenution"
        print(self.longestCommonSubsequence(text1, text2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
