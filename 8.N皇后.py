"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: N皇后
Link: https://leetcode.cn/problems/n-queens/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Backtracking, Hash Set, Pruning

Approach: 逐行放置皇后，利用三个哈希集合记录已占用的列、主对角线和副对角线，实现常数时间冲突检测，通过回溯枚举所有合法方案。

Time Complexity: \(O(n\cdot n! + kn^2)\)，其中 \(k\) 为合法方案数量。

Space Complexity: \(O(n)\)（不计答案存储空间）。

核心优化思想：将反复遍历判断转化为状态维护与哈希查询，用空间换时间。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def solveNQueens(self, n: int) -> list[list[str]]:

        ans:list[list[str]] = []
        path:list[str] = []
        rows: list[int] = []
        
        def f(row: int) -> None:
              
            if row == n:
                ans.append(path.copy())
                return
            for i in range(n):
                temp = ["."] * n 
                if(solve(i)):
                    temp[i] = "Q"
                    rows.append(i)
                    path.append("".join(temp))
                    f(row + 1)
                    path.pop()
                    rows.pop()
        
        def solve(pos: int) -> bool:
            n = len(rows)
            for row, col in enumerate(rows):
                if pos == col or pos ==  (n-row) + col or pos == col - (n-row):
                    return False
            return True

        f(0)
        return ans
    
    def solveNQueens2(self, n: int) -> list[list[str]]:
        ans: list[list[str]] = []
        rows: list[int] = []

        def is_valid(pos: int) -> bool:
            curr_row = len(rows)

            for row, col in enumerate(rows):
                if pos == col or abs(pos - col) == curr_row - row:
                    return False

            return True

        def f(row: int) -> None:

            if row == n:
                ans.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in rows
                ])
                return

            for col in range(n):
                if not is_valid(col):
                    continue

                rows.append(col)
                f(row + 1)
                rows.pop()

        f(0)
        return ans
    def solveNQueens3(self, n: int) -> list[list[str]]:
        ans: list[list[str]] = []
        path: list[int] = []

        cols: set[int] = set()
        diag1: set[int] = set()
        diag2: set[int] = set()

        def f(row: int) -> None:

            if row == n:
                ans.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in path
                ])
                return

            for col in range(n):

                # 1. 判断冲突
                if (
                    col in cols
                    or row - col in diag1
                    or row + col in diag2
                ):
                    continue

                # 2. 做出选择
                path.append(col)
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)

                # 3. 递归
                f(row + 1)

                # 4. 撤销选择
                path.pop()
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)

        f(0)
        return ans



    def solve(self) -> None:
        print(self.solveNQueens(8))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
