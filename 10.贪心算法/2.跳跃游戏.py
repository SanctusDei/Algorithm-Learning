"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 跳跃游戏
Link: https://leetcode.cn/problems/jump-game/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Greedy, BFS
Approach: Greedy + Layer Expansion
逐层遍历当前可达区间，计算下一层的最远可达边界。
如果能够到达最后一个下标，则返回 True。

Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        start, end = 1, min(nums[0] + 1, n)

        while start != end:
            max_l = 0
            for i in range(start, end):
                l = i + nums[i] + 1

                if l >= n:
                    return True
                max_l = max(max_l, l)

            start = end

            end = min(max_l, n)

        if end == n:
            return True
        return False

    def canJamp2(self, nums: list[int]) -> bool:
        farthest = 0
        n = len(nums)

        for i, jump in enumerate(nums):
            if i > farthest:
                return False

            farthest = max(farthest, i + jump)

            if farthest >= n -1:
                return True

        return True

    def solve(self) -> None:
        nums1 = [3, 1, 0, 0, 0, 0]
        nums2 = [1, 1, 1, 0]

        print(self.canJump(nums1))
        print(self.canJump(nums2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
