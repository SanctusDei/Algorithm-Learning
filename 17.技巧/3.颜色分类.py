"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 颜色分类
Link: https://leetcode.cn/problems/sort-colors/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Counting, Sorting
Approach: Counting Sort
Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def sortColors(self, nums: list[int]) -> None:

        cnt = Counter(nums)
        start = 0
        for k in range(3):
            for i in range(start, start + cnt[k]):
                nums[i] = k
            start += cnt[k]

    def sortColors2(self, nums: list[int]) -> None:

        left, i, right = 0, 0, len(nums) - 1

        while i <= right:
            if nums[i] == 0:
                nums[i], nums[left] = nums[left], nums[i]
                left += 1
                i += 1

            elif nums[i] == 2:
                nums[i], nums[right] = nums[right], nums[i]
                right -= 1

            else:
                i += 1

    def solve(self) -> None:

        nums = [2, 0, 2, 1, 1, 0]
        print(self.sortColors(nums))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
