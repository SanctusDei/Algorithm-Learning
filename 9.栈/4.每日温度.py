"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 每日温度
Link: https://leetcode.cn/problems/daily-temperatures/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Stack, Monotonic Stack
Approach: 维护一个存储元素下标的单调非递增栈，
          遇到更大的元素时连续弹栈并计算下标距离。
Time Complexity: O(n)
Space Complexity: O(n)"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)         
        ans = [0] * n
        stack: list[int] = []
        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                pos = stack.pop()
                ans[pos] = i - pos
            stack.append(i)
        return ans

    def solve(self) -> None:

        temperatures1 = [73, 74, 75, 71, 69, 72, 76, 73]
        temperatures2 = [30, 40, 50, 60]
        temperatures3 = [30, 60, 90]
        print(self.dailyTemperatures(temperatures1))
        print(self.dailyTemperatures(temperatures2))
        print(self.dailyTemperatures(temperatures3))
        

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
