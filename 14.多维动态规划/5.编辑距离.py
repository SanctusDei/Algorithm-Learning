"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 编辑距离
Link: https://leetcode.cn/problems/edit-distance/?envType=study-plan-v2&envId=top-100-liked
Tags: 字符串、二维动态规划
Approach:
    dp[i][j] 表示将 word1[:i] 转换为 word2[:j] 的最少操作次数。
    空前缀的边界为 dp[i][0] = i、dp[0][j] = j，分别对应删除和插入。
    两个末尾字符相同时，沿用 dp[i - 1][j - 1]。
    否则，从删除、插入和替换对应的三个子问题中取最小值，再加 1。
    最终返回 dp[m][n]，其中 m 和 n 分别是两个字符串的长度。
Time Complexity: O(mn)
Space Complexity: O(mn)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1

        return dp[-1][-1]

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
