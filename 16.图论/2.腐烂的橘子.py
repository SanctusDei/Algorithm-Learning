"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 腐烂的橘子
Link: https://leetcode.com/problems/rotting-oranges/
Tags: Array, Matrix, BFS
Approach: Multi-source BFS + Level-order Traversal
Time Complexity: O(mn)
Space Complexity: O(mn)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        m, n = len(grid), len(grid[0])

        direction = ((-1, 0), (1, 0), (0, -1), (0, 1))

        q = deque()

        k = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    k += 1
        ans = 0

        while q and k:
            for _ in range(len(q)):
                i, j = q.popleft()

                for dx, dy in direction:
                    x, y = i + dx, j + dy

                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                        grid[x][y] = 2
                        k -= 1
                        q.append((x, y))

            ans += 1

        return ans if k == 0 else -1

    def solve(self) -> None:

        grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
        print(self.orangesRotting(grid))

        grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
        print(self.orangesRotting(grid))

        grid = [[0, 2]]
        print(self.orangesRotting(grid))

        grid = [[0]]
        print(self.orangesRotting(grid))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
