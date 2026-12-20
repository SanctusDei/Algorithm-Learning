"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 只出现一次的数字
Link: https://leetcode.cn/problems/single-number/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Bit Manipulation
Approach: Bitwise XOR
Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def singleNumber(self, nums: list[int]) -> int:

        ans = 0

        for num in nums:
            ans = ans ^ num

        return ans

    def solve(self) -> None:

        nums = [2, 2, 1]
        print(self.singleNumber(nums))

        nums = [4, 1, 2, 1, 2]
        print(self.singleNumber(nums))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
