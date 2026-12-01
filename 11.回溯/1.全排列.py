"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 全排列
Link: https://leetcode.cn/problems/permutations/?envType=study-plan-v2&envId=top-100-liked
Tags: Backtracking, DFS, Array

Approach: 使用 path 维护当前排列，使用 visit 标记已选择的元素，通过递归枚举所有合法选择，并在递归返回后恢复现场。

Time Complexity: O(n × n!)

Space Complexity: O(n)，不计结果存储空间；计入结果则为 O(n × n!)。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def permute(self, nums: list[int]) -> list[list[int]]: 
        n = len(nums)
        ans = []
        path = []
        visit = [False] * n

        def backtrack(k: int) -> None:

            if k == 0:
                # 如何保存当前完整排列？
                ans.append(path.copy())
                return

            for i in range(n):

                if visit[i]:
                    continue

                # 1. 做出选择
                visit[i] = True
                path.append(nums[i])

                # 2. 递归探索
                backtrack(k-1)

                # 3. 撤销选择
                visit[i] = False
                path.pop()

        backtrack(n)
        return ans            


        
    def solve(self) -> None:
        nums = [1,2,3,4,5]
        print(self.permute(nums))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
