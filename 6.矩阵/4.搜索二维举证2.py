"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei
Problem: 搜索二维矩阵2
Link: https://leetcode.cn/problems/search-a-2d-matrix-ii/description/?envType=study-plan-v2&envId=top-100-liked
**Tags:** Array, Matrix, Two Pointers, Staircase Search

**Approach:** 右上角阶梯搜索（Staircase Search）

1. **核心思路：** 利用矩阵行、列均非递减的性质，从右上角开始搜索，每次比较可以排除一整行或一整列。

2. **状态设计：** 使用 `row` 和 `col` 表示当前搜索位置，同时表示剩余候选区域的上边界和右边界。

3. **循环不变式：** 如果 `target` 存在，则它一定仍位于尚未排除的候选区域 `matrix[row:m, 0:col+1]` 中。

4. **状态转移：**
   - `cur == target`：找到目标，返回 `True`。
   - `cur > target`：当前列不可能包含目标，`col -= 1`。
   - `cur < target`：当前行不可能包含目标，`row += 1`。

5. **终止条件：** 当 `row >= m` 或 `col < 0` 时，候选区域为空，返回 `False`。

6. **算法设计总结：** 通过单调移动指针，不断缩小候选区域。每次循环都能排除一行或一列，因此不需要额外的访问标记，也不会重复搜索已排除区域。

**Time Complexity:** O(m + n)，最多向下移动 m 次、向左移动 n 次。

**Space Complexity:** O(1)，只使用常数个辅助变量。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        """只用了最基础的dfs，会超时"""
        # 矩阵的长和宽
        m, n = len(matrix), len(matrix[0])
        # 以(x, y) 为右下角的矩阵是否存在有target的可能,
        def f(x:int, y:int) -> bool:
            # 不变量: x,y 一定是合法的，且进入的内层(x, y) 没有被判别过，外层已经被判别过存在target的可能
            # 判别过程
            # 停止条件
            # 找到了
            if matrix[x][y] == target:
                return True
            # 不存在的情况
            elif matrix[x][y] < target:
                return False
            # 分治 matrix[x][y] > target的情况
            else:
                # 检测x-1, y-1是否合法
                if 0<= x-1 < m and 0 <= y-1 < n:
                    return f(x-1, y) or f(x, y-1)
                elif 0<= x-1 < m:
                    return f(x-1, y)
                elif 0<= y-1 < n:
                    return f(x, y-1)
                else:
                    return False
        return f(m-1, n-1)
    
    def searchMatrix2(self, matrix:list[list[int]], target:int ) -> bool:
        """DFS + 记忆化 O(mn)/O(mn)"""
        
        m, n = len(matrix), len(matrix[0]) 

        @cache
        def f(x: int, y: int) -> bool:
            # 越界
            if x < 0 or y < 0:
                return False
            
            cur = matrix[x][y]

            # 找到目标
            if cur == target:
                return True

            # 当前值小于 target, 左上角区域不可能
            if cur < target:
                return False

            # 向上或者向左搜索
            return f(x - 1, y) or f(x, y - 1)
        return f(m - 1, n - 1) 
    
    def searchMatrix3(self, matrix:list[list[int]], target:int ) -> bool:
        """从右上角开始搜索"""
        
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0]) 
        # 状态变量
        row, col = 0, n - 1
        
        # 循环不变式: 如果 target 存在于原来的矩阵，那么它一定存在于当前尚未排除的候选区域中
        while row < m and col >= 0:

            cur = matrix[row][col]
            
            # 状态转移
            if cur == target:
                return True

            elif cur > target:
                col -= 1
            else:
                row += 1
        
        return False

    def solve(self) -> None:
        matrix1 = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
        target1 = 5

        matrix2 = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
        target2 = 20

        matrix3 = [[-1,3]]
        target3 = -1

        print(self.searchMatrix(matrix1, target1))
        print(self.searchMatrix(matrix2, target2))
        print(self.searchMatrix(matrix3, target3))

        print(self.searchMatrix2(matrix1, target1))
        print(self.searchMatrix2(matrix2, target2))
        print(self.searchMatrix2(matrix3, target3))
if __name__ == "__main__":
    solution = Solution()
    solution.solve()
