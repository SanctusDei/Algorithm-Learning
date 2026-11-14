"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 杨辉三角
Link: https://leetcode.cn/problems/pascals-triangle/description/?envType=study-plan-v2&envId=top-100-liked
Tags:
Approach:
Time Complexity: O()
Space Complexity: O()
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:

        @cache
        def f(n: int) -> list[int]:
            ans = [1] * n
            if n == 1:
                return [1]
            if n == 2:
                return [1, 1]
            for i in range(1, n - 1):
                ans[i] = f(n - 1)[i] + f(n - 1)[i - 1]
            return ans

        def g(n: int) -> list[list[int]]:
            ans = []
            for i in range(n):
                ans.append(f(i + 1))
            return ans

        return g(numRows)

    def generate2(self, numRows: int) -> list[list[int]]:
        """我的版本的优化版本"""

        @cache
        def f(n: int) -> list[int]:
            if n == 1:
                return [1]

            prev = f(n - 1)
            ans = [1] * n

            for i in range(1, n - 1):
                ans[i] = prev[i] + prev[i - 1]

            return ans

        return [f(i) for i in range(1, numRows + 1)]

    def solve(self) -> None:

        print(self.generate2(1))
        print(self.generate2(2))
        print(self.generate2(5))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
