"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 在排序数组中查找元素的第一个和最后一个位置
Link: https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Binary Search
Approach: 两次二分查找，分别确定目标元素的左右边界。
Time Complexity: O(log n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        def binary_search_left(nums:list[int], target: int) -> int:
            

                left, right = 0, len(nums)
                while left < right:
                    mid = (left + right) // 2  
                    val = nums[mid]
                    if val < target:
                        left = mid + 1
                    else:
                        right = mid
                return left

        def binary_search_right(nums:list[int], target: int) -> int:
                left, right = 0, len(nums)
                while left < right:
                    
                    mid = (left + right) // 2  
                    val= nums[mid]
                    if val <= target:
                        left = mid + 1
                    else:
                        right = mid
                return left

        left = binary_search_left(nums, target)
        right = binary_search_right(nums, target) - 1
        if left > right:
            return [-1, -1]
        return [left, right]
    from bisect import bisect_left, bisect_right


    def searchRange2(self, nums: list[int], target: int) -> list[int]:
        left = bisect_left(nums, target)
        right = bisect_right(nums, target) - 1

        return [left, right] if left <= right else [-1, -1]

    def solve(self) -> None:
        nums = [5,7,7,8,8,10]
        target = 8
        print(self.searchRange(nums, target))

        nums = [5,7,7,8,8,10]
        target = 6
        print(self.searchRange(nums, target))

        nums = []
        target = 0
        print(self.searchRange(nums, target))



if __name__ == "__main__":
    solution = Solution()
    solution.solve()
