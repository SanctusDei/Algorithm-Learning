"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 矩阵置零
Link: https://leetcode.cn/problems/set-matrix-zeroes/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Matrix, Hash Table, In-place Algorithm

Approach:

使用矩阵的第一行和第一列作为标记空间，避免额外创建哈希表。
1. 使用两个布尔变量记录第一行、第一列是否原本存在零。
2. 遍历内部矩阵，如果 matrix[i][j] == 0，则将 matrix[i][0] 和 matrix[0][j] 设置为 0。
3. 再次遍历内部矩阵，根据第一行和第一列的标记完成置零。
4. 最后根据最初保存的两个布尔变量，处理第一行和第一列。
Time Complexity: (O(mn))

Space Complexity: (O(1))
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def setZeroes(self, martrix: list[list[int]]) -> None:
        """暴力"""
        m = len(martrix)
        n = len(martrix[0])
        
        groups = defaultdict(list)
        
        for i in range(m):
            for j in range(n):
                if martrix[i][j] == 0:
                    groups[i].append(j)
        for i, j_ in groups.items():
            martrix[i][:] = [0] * n
            for j in j_:
                for k in range(m):
                    martrix[k][j] = 0
    def setZeroes2(self, matrix: list[list[int]]) -> None:
        """ 初步优化 使用两个set() 删除重复置零的行和列 空间复杂度O(m + n)"""

        m, n = len(matrix), len(matrix[0])

        rows = set()
        cols = set()

        # 记录存在0的行和列
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    rows.add(i)
                    cols.add(j)

        # 统一置零
        for i in range(m):
            for j in range(n):
                if i in rows or j in cols:
                    matrix[i][j] = 0
    
    def setZeroes3(self, matrix: list[list[int]]) -> None:
        """使用第一行、第一列作为标记 空间复杂度O(1)"""

        m, n = len(matrix), len(matrix[0])

        # 记录第一行、第一列原本是否包含 0
        first_row_zero = any(matrix[0][j] == 0 for j in range(n))
        first_col_zero = any(matrix[i][0] == 0 for i in range(m)) 
        
        # 第一阶段，用首行、首列记录标记
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # 第二阶段，根据标记修改内部矩阵
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # 第三阶段: 处理第一行
        if first_row_zero:
            matrix[0][:] = [0] * n

        # 第四阶段: 处理第一列
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0



    def solve(self) -> None:
        matrix1 = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        matrix2 = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]

        self.setZeroes3(matrix1)
        self.setZeroes3(matrix2)
        
        from rich.console import Console
        console = Console()
        console.print(matrix1)
        console.print(matrix2)



if __name__ == "__main__":
    solution = Solution()
    solution.solve()
