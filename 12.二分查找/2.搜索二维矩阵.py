"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 搜索二维矩阵
Link: https://leetcode.cn/problems/search-a-2d-matrix/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Matrix, Binary Search
Approach: 将二维矩阵映射为虚拟一维有序数组，
          通过整除和取模转换下标，进行二分查找。
Time Complexity: O(log(m * n))
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        
        left, right = 0, m
        while left < right:
            
            mid = (left + right) // 2
            
            if matrix[mid][0] <= target:
                left = mid + 1
            else:
                right = mid
        if left == 0:
            return False

        row = left - 1
        left, right = 0, n

        while left < right:
            
            mid = (left + right) // 2

            if matrix[row][mid] == target:
                return True
            elif matrix[row][mid] < target:
                left = mid + 1
            else:
                right = mid
        return False

    def searchMatrix2(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n

        while left < right:
            mid = (left + right) // 2
            val = matrix[mid // n][mid % n]

            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid

        return False       

    def solve(self) -> None:
        matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
        target = 1333
        print(self.searchMatrix(matrix, target))
        

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
