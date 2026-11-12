"""
Author: SanctusDei  
Email: jiahaog006@gmail.com  
Homepage: https://github.com/SanctusDei

Problem: 旋转图像（LeetCode 48）  
Link: https://leetcode.cn/problems/rotate-image/

Tags: Array, Matrix, Simulation, In-place Algorithm

Approach: 分层旋转 + 四元素原地交换

**1. 问题建模（Problem Modeling）**

给定一个 n × n 的二维矩阵，要求将其顺时针旋转 90°，且必须原地修改矩阵，不能创建额外的二维数组。

核心规律：矩阵可以从外向内划分为若干层，每一层可以通过四个对应元素的循环置换完成旋转。

**2. 任务拆分（Task Decomposition）**

采用双层循环，将整体任务拆分为两个层次：

- 外层循环：每次完成一层矩阵的旋转。
- 内层循环：每次完成一组四元素的顺时针轮换。

矩阵需要处理的层数为 `n // 2`，当前层 `layer` 的边界为：

- 上边界、左边界：`layer`
- 下边界、右边界：`n - 1 - layer`

每层需要处理 `n - 2 * layer - 1` 组四元素。

**3. 状态设计（State Design）**

- `n`：矩阵边长。
- `layer`：当前处理的层下标，也是当前层的上、左边界。
- `last`：当前层的下、右边界。
- `col`：当前正在处理的四元素组在顶部边上的列下标。

其中 `last = n - 1 - layer`，可以通过已有状态直接计算，无需额外维护每层的边长与旋转次数。

**4. 循环不变式（Loop Invariant）**

外层循环：

每次开始处理新一层时，所有外侧层均已完成正确旋转，当前层及其内部尚未处理。

内层循环：

每次开始处理新的一组四元素时，此前的四元素组均已完成旋转，当前组尚未处理。

通过维持这两个不变式，可以保证每组元素恰好处理一次，不会重复交换或遗漏。

**5. 状态转移（State Transition）**

每次内层循环，通过四元素循环置换完成一次旋转：

`左侧 → 顶部 → 右侧 → 底部 → 左侧`

对于当前层 `layer` 和顶部列 `col`，四个对应位置分别为：

- 顶部：`matrix[layer][col]`
- 右侧：`matrix[col][last]`
- 底部：`matrix[last][n - 1 - col]`
- 左侧：`matrix[n - 1 - col][layer]`

使用 Python 元组解包实现原地交换，无需额外创建矩阵。

**6. 进度与终止条件（Progress & Termination）**

- 内层：`col` 从 `layer` 遍历到 `last - 1`，每轮完成一组四元素轮换。
- 外层：`layer` 从 0 遍历到 `n // 2 - 1`，每轮完成一层旋转。
- 所有层处理结束后，矩阵旋转完成。
- 当 n 为奇数时，中心元素无需移动。

**7. 算法设计总结（Algorithm Design）**

本题采用任务驱动式循环设计，每轮循环都对应一项明确的工作。

设计过程：

问题建模 → 发现分层规律 → 拆分任务 → 定义状态 → 建立循环不变式 → 设计状态转移 → 确定终止条件 → 分析复杂度。

核心收获：

- 先定义每轮循环完成什么，再决定使用 `for` 还是 `while`。
- 将复杂任务拆分为具有明确职责的子任务。
- 使用循环不变式保证每次状态转移的正确性。
- 尽量减少可以由其他变量推导出来的冗余状态。
- 让循环变量直接体现任务进度，降低额外维护计数器的需求。

Time Complexity: O(n²)

每层需要处理 `n - 2 * layer - 1` 组元素，总操作次数为 Θ(n²)，每组交换均为常数时间。

Space Complexity: O(1)

直接在原矩阵上进行四元素交换，仅使用常数个辅助变量，不创建额外矩阵。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """第一次体验真正的算法编写"""
        n = len(matrix)
        # 进度变量，最外层
        m = n 
        # 初始位置
        row = col = 0

        # while循环每次执行每层的旋转
        # nums为进度变量
        while m:
            
            # 计算当前层数所需旋转处理的个数
            nums = m-1

            # 如果当前层数需要旋转的处理的数字个数为0，直接退出循环，不要进入下方旋转处理
            if nums == 0:
                break

            # 处理nums每次旋转
            for i in range(nums):
                # 状态转移（即旋转）
                (
                    matrix[row][col],
                    matrix[col][n - 1 - row],
                    matrix[n - 1 - row][n - 1 - col],
                    matrix[n - 1 - col][row],
                ) = (
                    matrix[n - 1 - col][row],
                    matrix[row][col],
                    matrix[col][n - 1 - row],
                    matrix[n - 1 - row][n - 1 - col],
                )

                # 到处理了nums个就直接停止
                if i == nums - 1:
                    break
                # 处理col 确保下一循环状态正常
                col += 1
            # 跟新新一轮的row和col
            row += 1
            col = row
            # 处理进度变量
            m -= 2

    def rotate2(self, matrix: list[list[int]]) -> None:
        """
        
        继续优化我的代码，让循环逻辑更具清晰

        算法核心：分层旋转+ 四元数原地交换
        
        """
       
        n = len(matrix)
        
        # 每一轮处理一层
        # layer 代表当前正常处理的层的下标
        for layer in range(n // 2):
            # 外层循环不变式：每进入新的一层,所有外侧层都已经完成正确旋转，当前层以及其内部尚未处理

            # 当前层所需处理的元素的列下标
            last = n - 1 - layer  
            
            # 每一轮完成一组四元素交换
            for col in range(layer, last):
            # 每次开始一组四元素轮换的时候，当前层中此前的元素组已经全部旋转完成，当前这一组尚未处理
                (
                    matrix[layer][col],
                    matrix[col][last],
                    matrix[last][n - 1 - col],
                    matrix[n - 1 - col][layer],
                ) = (
                    matrix[n - 1 - col][layer],
                    matrix[layer][col],
                    matrix[col][last],
                    matrix[last][n - 1 - col],
                )



    def solve(self) -> None:

        matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix2 = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]

        self.rotate2(matrix1)
        self.rotate2(matrix2)

        print(matrix1)
        print(matrix2)


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
