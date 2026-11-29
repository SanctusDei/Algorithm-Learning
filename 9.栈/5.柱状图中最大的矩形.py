"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 柱状图中最大的矩形
Link: https://leetcode.cn/problems/largest-rectangle-in-histogram/description/?envType=study-plan-v2&envId=top-100-liked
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


class Solution:

    def largestRectangleArea(self, heights: list[int]) -> int:

        stack: list[int] = []
        stack.append(-1)
        heights.append(0)
        ans =  heights[0] 

        for i, height in enumerate(heights):

            while height < heights[stack[-1]]:
                pos = stack.pop()
                w = i - stack[-1] - 1
                ans = max(ans, w * heights[pos])
            stack.append(i) 
        return ans



    def solve(self) -> None:
        heights1 = [2, 1, 5, 6, 2, 3]
        heights2 = [2, 4]
        print(self.largestRectangleArea(heights1))
        print(self.largestRectangleArea(heights2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
