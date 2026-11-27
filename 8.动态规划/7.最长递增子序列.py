"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最长递增子序列
Link: https://leetcode.cn/problems/longest-increasing-subsequence/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Greedy, Binary Search

Approach:
维护严格递增数组 tails，其中 tails[i] 表示长度为 i + 1
的严格递增子序列的最小结尾元素。

遍历原数组，通过二分查找找到 tails 中第一个大于或等于
当前元素的位置。如果该位置不存在，则追加当前元素，
延长最长递增子序列；否则替换该位置的元素，减小对应
长度子序列的结尾值，提高后续扩展的可能性。

最终 tails 的长度即为最长递增子序列的长度。

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def lengthOfLIS(self, nums: list[int]) -> int:
        """动态规划"""
        n = len(nums)
        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[i] <= nums[j]:
                    continue
                dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
    
    def lengthOfLIS2(self, nums: list[int]) -> int:
        tails = []

        for num in nums:
            pos = bisect_left(tails, num)

            if pos == len(tails):
                tails.append(num)

            else: 
                tails[pos] = num
        return len(tails)

    def binary_search(nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            
            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1
        return -1 

    def binary_left(nums: list[int], target:int) -> int :
        """返回第一个大于等于的"""
        left, right = 0, len(nums)

        while left < right:
            mid = (left + right) // 2

            if nums[mid] < target:
                left = mid + 1

            else:
                right = mid

        return left
    def binary_right(nums: list[int], target:int) -> int :
        """返回第一个大于的"""
        left, right = 0, len(nums)

        while left < right:
            mid = (left + right) // 2

            if nums[mid] <= target:
                left = mid + 1

            else:
                right = mid

        return left


    
    def solve(self) -> None:
        nums = [10, 9, 2, 5, 3, 7, 101, 18] 
        print(self.lengthOfLIS(nums))



if __name__ == "__main__":
    solution = Solution()
    solution.solve()

