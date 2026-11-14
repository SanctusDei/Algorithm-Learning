"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 爬楼梯
Link: https://leetcode.cn/problems/climbing-stairs/?envType=study-plan-v2&envId=top-100-liked
Tags: Dynamic Programming、Recursion、Memoization、Top-Down DP

Approach: 采用记忆化搜索（自顶向下动态规划）。定义 f(n) 表示爬到第 n 级台阶的方案数。每次可以从第 n-1 级爬 1 级，或从第 n-2 级爬 2 级，因此状态转移方程为 \(f(n)=f(n-1)+f(n-2)\)。设置边界条件 f(0) = f(1) = 1，使用 @cache 缓存已经计算过的状态，避免重复递归计算。

Time Complexity: \(O(n)\)，共有 \(n+1\) 个状态，每个状态最多计算一次。

Space Complexity: \(O(n)\)，缓存需要 \(O(n)\) 空间，递归调用栈最深为 \(O(n)\)。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf

    
class Solution:

    def climbStairs(self, n: int) -> int:

        @cache
        def f(n: int) -> int:
            if n == 0 or n == 1:
                return 1
            return f(n-1) + f(n-2)
        return f(n)
    def climbStairs2(self, n: int) -> int:
        """动态规划迭代法"""
        if n <= 1:
            return 1
        a, b = 1, 1

         for _ in range(2, n + 1):
             a, b = b, a + b
        return b

    def solve(self) -> None:
        print(self.climbStairs(2))
        print(self.climbStairs(3))
        print(self.climbStairs(5))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
