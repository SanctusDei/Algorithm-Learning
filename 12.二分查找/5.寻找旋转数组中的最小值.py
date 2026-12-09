"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 寻找旋转排序数组中的最小值
Link: https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Binary Search
Approach: 利用旋转排序数组相对于末尾元素的二段性，
          二分查找第一个小于或等于末尾元素的位置，
          该位置即为数组最小值所在位置。
Time Complexity: O(log n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def findMin(self, nums: list[int]) -> int:

        def binary_search_min(nums:list[int]) -> int:
            left, right = 0, len(nums)
            min_val = float("inf")
            while left < right:
                mid = (left + right) // 2

                if nums[left] <= nums[mid]:
                    min_val = min(min_val, nums[left])
                    left = mid + 1
                else:
                    min_val = min(nums[mid], min_val)
                    right = mid
            return min_val
        return binary_search_min(nums)
    
    def findMin2(self, nums: list[int]) -> int:
        left, right = 0, len(nums)

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[-1]:
                left = mid + 1
            else:
                right = mid 

            return nums[left]

    def solve(self) -> None:
        nums = [3, 4, 5, 1, 2]
        print(self.findMin(nums))

        nums = [4, 5, 6, 7, 0, 1, 2]
        print(self.findMin(nums))

        nums = [11, 13, 15, 17]
        print(self.findMin(nums))

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
