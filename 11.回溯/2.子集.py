"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 子集
Link: https://leetcode.cn/problems/subsets/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Backtracking, DFS, Array

Approach: 通过 start 限制元素的选择范围，保证选择的下标严格递增，在每个递归节点收集当前子集，并通过回溯恢复路径状态。

Time Complexity: O(n · 2ⁿ)

Space Complexity: O(n)，不计结果存储空间。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def subsets(self, nums: list[int]) -> list[list[int]]:

        n = len(nums)
        ans = []
        path = []
        
        def f(start: int) -> None:
            
            ans.append(path.copy()) 
            for i in range(start, n):

                path.append(nums[i])

                f(i + 1)

                path.pop()
        f(0)
        return ans


                

    def solve(self) -> None:
        nums = [1, 2, 3]
        print(self.subsets(nums))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
