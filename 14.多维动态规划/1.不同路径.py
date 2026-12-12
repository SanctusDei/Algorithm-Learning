"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 不同路径
Link: https://leetcode.cn/problems/unique-paths/?envType=study-plan-v2&envId=top-100-liked
Tags:
Approach:
Time Complexity: O()
Space Complexity: O()
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import comb, gcd, inf


class Solution:
    def UniquePaths(self, m: int, n: int) -> int:
        """二维dp"""

        dp = [[0] * n for _ in range(m)]

        dp[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i - 1 >= 0:
                    dp[i][j] += dp[i - 1][j]

                if j - 1 >= 0:
                    dp[i][j] += dp[i][j - 1]

        return dp[m - 1][n - 1]

    def UniquePaths2(self, m: int, n: int) -> int:
        """一维dp 空间优化"""

        dp = [1] * n

        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]

        return dp[-1]

    def UniquePaths3(self, m: int, n: int) -> int:

        return comb(m + n - 2, n - 1)

    def solve(self) -> None:

        m = 3
        n = 7
        print(self.UniquePaths(m, n))

        m = 3
        n = 2
        print(self.UniquePaths(m, n))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
