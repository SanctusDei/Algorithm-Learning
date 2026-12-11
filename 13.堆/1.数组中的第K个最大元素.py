"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 数组K中的第K个最大元素 
Link: https://leetcode.cn/problems/kth-largest-element-in-an-array/description/?envType=study-plan-v2&envId=top-100-liked
Tags:
Approach:
Time Complexity: O()
Space Complexity: O()
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush, heapreplace
from math import gcd, inf
from random import randint


class Solution:

    def findKthLargest(self, nums: list[int], k: int) -> int:
        """小根堆"""

        heap =  nums[:k]

        heapify(heap)

        for i in range(k, len(nums)):

            if nums[i] > heap[0]:

                heapreplace(heap, nums[i])
        
        return heap[0]

    def findKthLargest2(self, nums: list[int], k:int) -> int:
        """快排选择"""
        
        def partition(left: int, right: int) -> int:

            p = randint(left, right)
            nums[p], nums[right] = nums[right] , nums[p]

            prvot = nums[right]
            i = left

            for j in range(left, right):
                if nums[j] < prvot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
            nums[i], nums[right] = nums[right], nums[i]
            return i
        
        target = len(nums) - k 
        left, right = 0, len(nums) - 1
        
        while left <= right:

            mid = partition(left, right)

            if mid ==  target:
                return nums[mid]
            elif mid < target:
                left = mid + 1
            else:
                right = mid - 1
    def findKthLargest3(self, nums: list[int], k:int) -> int:
        """随机化快速选择 + 三路分区"""
        
        def partition(left: int, right: int) -> tuple[int, int]:
            pivot = nums[randint(left, right)]

            lt, i, gt = left, left, right

            while i <= gt:
                if nums[i] < pivot:
                    nums[lt] ,nums[i] = nums[i] ,nums[lt]
                    lt += 1
                    i += 1
                elif nums[i] > pivot:
                    nums[gt] ,nums[i] = nums[i], nums[gt]
                    gt -= 1

                else:
                    i += 1
            return lt, gt
        
        target = len(nums) - k
        left, right = 0, len(nums) - 1

        while left <= right:
            lt, gt = partition(left, right)

            if target < lt:
                right = lt - 1
            elif target > gt: 
                left = gt + 1
            else:
                return nums[target]


    def solve(self) -> None:
        nums = [3,2,1,5,6,4]
        k = 2
        print(self.findKthLargest3(nums, k))

        nums = [3,2,3,1,2,4,5,5,6]
        k = 4
        print(self.findKthLargest3(nums, k))

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
