"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 组合总和
Link: https://leetcode.cn/problems/combination-sum/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Backtracking, DFS, Pruning
Approach:
通过回溯枚举所有可能的组合，使用 start 限制
搜索范围以避免重复组合，并利用排序进行剪枝。
递归时传入当前下标 i，允许重复选择同一元素。

Time Complexity: O(N^D × D)
Space Complexity: O(D)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        ans:list[list[int]] = []
        temp: list[int] = []
        candidates.sort()
        
        def f(n:int, start:int) -> None:

            if n == 0:
                ans.append(temp.copy())
                return 

            for i in range(start, len(candidates)):
                num = candidates[i]
                if num > n:
                    break
                temp.append(num)
                f(n-num, i)
                temp.pop()
        f(target, 0)
        return ans

    def solve(self) -> None:

        candidates1 = [2, 3, 6, 7]
        target1 = 7
        print(self.combinationSum(candidates1, target1))

        candidates2 = [2, 3, 5]
        target2 = 8
        print(self.combinationSum(candidates2, target2))
        
        candidates3 = [2]
        target3 = 1
        print(self.combinationSum(candidates3, target3))



if __name__ == "__main__":
    solution = Solution()
    solution.solve()
