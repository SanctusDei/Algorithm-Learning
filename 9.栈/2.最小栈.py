"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最小栈
Link: https://leetcode.cn/problems/min-stack/?envType=study-plan-v2&envId=top-100-liked
Tags:
Approach:
Time Complexity: O()
Space Complexity: O()
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf
class MinStack:
    """辅助栈"""
    def __init__(self):

        self._stack = []
        self._min_stack = []

    def push(self, value: int) -> None:

        self._stack.append(value)
        
        if not self._min_stack:
            self._min_stack.append(value)
        else:
            self._min_stack.append(
                min(value, self._min_stack[-1])
            )


    def pop(self) -> None:
        
        self._stack.pop()
        self._min_stack.pop()

        

    def top(self) -> int:
        
        return self._stack[-1]
        

    def getMin(self) -> int:

        return self._min_stack[-1]
class MinStack2:
    """差值编码"""

    def __init__(self):
        self.stack: list[int] = []
        self.min_val = 0

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min_val = val
            return

        diff = val - self.min_val
        self.stack.append(diff)

        if diff < 0:
            self.min_val = val

    def pop(self) -> None:

        diff = self.stack.pop()

        if diff < 0:
            self.min_val -= diff

    def top(self) -> int:
        
        diff = self.stack[-1]
        return self.min_val + max(diff, 0)

    def getMin(self) -> int:
        return self.min_val

class Solution:

    
    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
