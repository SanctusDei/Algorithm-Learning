"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 寻找重复数
Link: https://leetcode.cn/problems/find-the-duplicate-number/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Two Pointers, Sorting
Approach: Cyclic Sort, Floyd's Cycle Detection
Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def findDuplicate(self, nums: list[int]) -> int:

        i = 0

        while i < len(nums):
            j = nums[i] - 1

            if i == j:
                i += 1
            elif nums[i] == nums[j]:
                return nums[i]
            else:
                nums[i], nums[j] = nums[j], nums[i]

    def findDuplicate2(self, nums: list[int]) -> int:
        slow = fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow

    def solve(self) -> None:

        nums = [1, 3, 4, 2, 2]
        print(self.findDuplicate(nums))

        nums = [3, 1, 3, 4, 2]
        print(self.findDuplicate2(nums))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
