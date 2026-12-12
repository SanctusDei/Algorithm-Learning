"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 64. 最小路径和（Minimum Path Sum）
Link: https://leetcode.cn/problems/minimum-path-sum/
Tags: Array, Matrix, Dynamic Programming
Approach: 2D Dynamic Programming
Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:

        m, n = len(grid), len(grid[0])

        dp = [[float("inf")] * n for _ in range(m)]

        dp[0][0] = grid[0][0]

        for i in range(m):
            for j in range(n):
                if i - 1 >= 0:
                    dp[i][j] = min(dp[i - 1][j] + grid[i][j], dp[i][j])

                if j - 1 >= 0:
                    dp[i][j] = min(dp[i][j - 1] + grid[i][j], dp[i][j])

        return dp[-1][-1]

    def solve(self) -> None:
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        print(self.minPathSum(grid))
        grid = [[1, 2, 3], [4, 5, 6]]
        print(self.minPathSum(grid))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
