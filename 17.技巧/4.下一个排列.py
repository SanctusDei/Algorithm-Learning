"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 下一个排列
Link: https://leetcode.cn/problems/next-permutation/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Two Pointers
Approach: Greedy, Suffix Reversal
Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:

        n = len(nums)

        # 寻找第一个升序对
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        # 寻找右侧刚好比 nums[i] 大的元素
        if i >= 0:
            j = n - 1

            while nums[j] <= nums[i]:
                j -= 1

            nums[i], nums[j] = nums[j], nums[i]

        # 3. 双指针原地翻转后缀
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    def solve(self) -> None:

        nums = [1, 2, 3]
        self.nextPermutation(nums)
        print(nums)

        nums = [3, 2, 1]
        self.nextPermutation(nums)
        print(nums)

        nums = [1, 1, 5]
        self.nextPermutation(nums)
        print(nums)


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
