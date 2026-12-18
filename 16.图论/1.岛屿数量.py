"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 岛屿数量
Link: https://leetcode.cn/problems/number-of-islands/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Graph, DFS, Matrix
Approach: Depth-First Search (DFS), Flood Fill
Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        m, n = len(grid), len(grid[0])

        direction = {
            (-1, 0),  # 上
            (1, 0),  # 下
            (0, -1),  # 左
            (0, 1),  # 由
        }

        ans = 0

        isvisit = [[0] * n for _ in range(m)]

        def dfs(row: int, col: int) -> None:

            isvisit[row][col] = 1

            for dx, dy in direction:
                x = row + dx
                y = col + dy

                if (
                    0 <= x < m
                    and 0 <= y < n
                    and not isvisit[x][y]
                    and grid[x][y] == "1"
                ):
                    dfs(x, y)

        for i in range(m):
            for j in range(n):
                if isvisit[i][j] or grid[i][j] == "0":
                    continue
                dfs(i, j)
                ans += 1
        return ans

    def numIslands2(self, grid: list[list[str]]) -> int:

        m, n = len(grid), len(grid[0])
        ans = 0

        direction = ((-1, 0), (1, 0), (0, -1), (0, 1))

        def dfs(row: int, col: int) -> None:
            grid[row][col] = "0"

            for dx, dy in direction:
                x, y = row + dx, col + dy

                if 0 <= x < m and 0 <= y < n and grid[x][y] == "1":
                    dfs(x, y)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    dfs(i, j)
                    ans += 1

        return ans

    def solve(self) -> None:
        grid = [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
        ]
        print(self.numIslands(grid))

        grid = [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
        print(self.numIslands(grid))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
