"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 搜索插入位置
Link: https://leetcode.cn/problems/search-insert-position/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Binary Search
Approach: 左闭右开二分查找，寻找第一个大于或等于 target 的位置。
Time Complexity: O(log n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def searchInsert(self, nums: list[int], target: int) -> int:

        left, right = 0, len(nums)
        
        while left < right:
            
            mid = (left + right) // 2
            
            if nums[mid] == target:
                return mid
            
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid

        return left
        

    def solve(self) -> None:
        nums = [1, 3, 5, 6]
        target = 5
        print(self.searchInsert(nums, target))
        nums = [1, 3, 5, 6]
        target = 2
        print(self.searchInsert(nums, target))
        nums = [1, 3, 5, 6]
        target = 7
        print(self.searchInsert(nums, target))




if __name__ == "__main__":
    solution = Solution()
    solution.solve()
