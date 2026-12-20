"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 多数元素
Link: https://leetcode.cn/problems/majority-element/description/?envType=study-plan-v2&envId=top-100-liked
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
    def majorityElement(self, nums: list[int]) -> int:

        tol = Counter(nums)
        ans = sorted(tol, key=lambda x: tol[x], reverse=True)
        return ans[0]

    def majorityElement2(self, nums: list[int]) -> int:
        """摩尔投票法"""

        count = 0
        candidate = 0

        for x in nums:
            if count == 0:
                candidate = x

            if x == candidate:
                count += 1

            else:
                count -= 1

        return candidate

    def solve(self) -> None:
        nums = [3, 2, 3]
        print(self.majorityElement2(nums))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
