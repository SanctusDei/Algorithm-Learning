"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 搜索旋转排序数组
Link: https://leetcode.cn/problems/search-in-rotated-sorted-array/?envType=study-plan-v2&envId=top-100-liked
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

    def search(self, nums: list[int], target: int) -> int:

        def binary_cir_left(nums: list[int], target: int) -> int:

            left, right = 0, len(nums)
            while left < right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    return mid
                
                if nums[left] <= nums[mid]:
                    
                    if nums[left] <= target < nums[mid]:
                        right = mid
                    else:
                        left = mid + 1
                else:
                    if nums[mid] <  target <= nums[right -1]:
                        left = mid + 1
                    else:
                        right = mid
            return -1
        return binary_cir_left(nums, target)
        
        
    
    def solve(self) -> None:
        nums = [4, 5, 6, 7, 0, 1, 2]
        target = 0
        print(self.search(nums, target))

        nums = [4, 5, 6, 7, 0, 1, 2]
        target = 3
        print(self.search(nums, target))
if __name__ == "__main__":
    solution = Solution()
    solution.solve()
