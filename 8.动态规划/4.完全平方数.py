"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 完全平方数
Link: https://leetcode.cn/problems/perfect-squares/description/?envType=study-plan-v2&envId=top-100-liked
Tags: 动态规划、完全背包、数学、广度优先搜索
Approach:
将问题抽象为恰好装满的完全背包问题：目标整数 $n$ 视为背包总容量，所有不大于 $n$ 的完全平方数 $j^2$ 视为重量为 $j^2$、价值为 $1$ 且可无限次使用的物品。
定义 dp[i] 为和为 i 的完全平方数的最少数量。初始化 dp[0] = 0，其余 dp[1..n] = inf；
外层从小到大枚举容量 i（$1 \sim n$），内层枚举所有满足 $j^2 \le i$ 的完全平方数，通过状态转移方程 dp[i] = min(dp[i], dp[i - j * j] + 1) 求解。
Time Complexity: $O(n\sqrt{n})$（外层循环执行 $n$ 次，内层循环最多枚举 $\sqrt{i}$ 个完全平方数）
Space Complexity: $O(n)$（需要维护长度为 $n + 1$ 的一维 dp 数组）
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf, sqrt
import math

class Solution:
    
    def numSquares(self, n: int) -> int: 
        
        dp = [1 if math.isqrt(i) ** 2 == i else float("inf") for i in range(n + 1)]
        
        for i in range(2, n + 1):
            dp[i] = min(dp[i], min(dp[j] + dp[i - j] for j in range(1, i//2 + 1)))

        return dp[n]
    
    def numSquares2(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]

    
    def solve(self) -> None:

        print(self.numSquares(12))
        print(self.numSquares(13))

        



if __name__ == "__main__":
    solution = Solution()
    solution.solve()
