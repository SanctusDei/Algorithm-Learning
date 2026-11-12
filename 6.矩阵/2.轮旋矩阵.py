"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 螺旋矩阵
Link: https://leetcode.cn/problems/spiral-matrix/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Matrix, Simulation

Approach: 使用方向数组记录右、下、左、上四个方向。每访问一个元素就标记当前位置，若下一位置越界或已访问，则顺时针旋转方向，直到遍历全部 \(m \times n\) 个元素。

Time Complexity: \(O(mn)\)

Space Complexity: \(O(1)\)，不计算返回结果数组。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def spiralOrder(self, matrix: list[list[str]]) -> list[int]:
        """模拟 移动驱动是大粪"""

        ans = []
        m, n = len(matrix), len(matrix[0])
        # 四个方向
        d = [
            [0, 1],  # 向右
            [1, 0],  # 向下
            [0, -1], # 向左
            [-1, 0], # 向上
        ]
        d_flag = 0
        # 起始位置
        x = y = 0
        step = 1
        ans.append(matrix[0][0])
        matrix[0][0] = 101
        tol_step = m * n

        while step < tol_step:
            dy = d[d_flag][0] # 向上下移动
            dx = d[d_flag][1] # 向左右移动
            nx = x + dx
            ny = y + dy
            if (
                not (0 <= nx < n and 0 <= ny < m )
                or matrix[ny][nx] > 100
            ):
                d_flag = (d_flag + 1) % 4
                continue
            x, y = nx, ny
            ans.append(matrix[y][x])
            matrix[y][x] = 101
            step += 1
        return ans

    def spiralOrder2(self, matrix: list[list[int]]) -> list[int]:
        """方向模拟 + 原地标记 访问驱动更优雅"""
        m, n = len(matrix), len(matrix[0])
        total = m * n
        ans = []

        # 方向: 右 下 左 下
        directions = (
            (0, 1),
            (1, 0),
            (0, -1),
            (-1, 0)
        )
        row = col = direction = 0
        for step in range(total):

            # 记录当前位置并标记已访问
            ans.append(matrix[row][col])
            matrix[row][col] = 101

            # 所有元素都已经访问:
            if step == total - 1:
                break

            # 计算下一个位置
            dr, dc = directions[direction]
            nr, nc = row + dr, col + dc

            # 越界或已经访问，则顺时针转向
            if not (0 <= nr < m and 0 <= nc < n) or matrix[nr][nc] == 101:
                direction = (direction + 1) %4
                dr, dc = directions[direction]
                nr, nc = row +dr, col + dc

            row, col = nr, nc
        return ans

    def solve(self) -> None:
        matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix2 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]

        print(self.spiralOrder2(matrix1))
        print(self.spiralOrder2(matrix2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
