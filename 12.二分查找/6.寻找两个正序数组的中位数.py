"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 寻找两个正序数组的中位数
Link: https://leetcode.cn/problems/median-of-two-sorted-arrays/?envType=study-plan-v2&envId=top-100-liked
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

    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:

        m, n = len(nums1) , len(nums2)

        def get_kth(k: int) -> int:
            i, j = 0, 0
            
            while True:

                if i == m:
                    return nums2[j + k - 1]

                if j == n:
                    return nums1[i + k -1]

                if k == 1:
                    return min(nums1[i], nums2[j])

                new_i = min(i + k // 2, m) - 1
                new_j = min(j + k // 2, n) - 1

                if nums1[new_i] <= nums2[new_j]:
                    k -= new_i - i + 1
                    i = new_i + 1
                else:
                    k -= new_j - j + 1
                    j = new_j + 1
        k1 = (m + n + 1) // 2
        k2 = (m + n + 2) // 2
        return (get_kth(k1) + get_kth(k2)) / 2
    
       
    def findMedianSortedArrays2(self, nums1: list[int], nums2: list[int]) -> float:
        A, B = nums1, nums2

        if len(A) > len(B):
            A, B = B, A
        m, n = len(A), len(B)
        total = m + n
        half = (total + 1) // 2

        # 搜索分割位置
        left, right = 0, m + 1;

        while left < right:

            i = (left + right) // 2
            j = half - i

            # 获取四个边界的元素
            A_left = A[i-1] if i > 0 else float("-inf")
            A_right = A[i] if i< m else float("inf")
            
            B_left = B[j-1] if j > 0 else float("-inf")
            B_right = B[j] if j < n else float("inf")

            # i 太大
            if A_left > B_right:
                right = i

            # i 太小
            elif B_left > A_right:
                left = i + 1

            else:
                left_max = max(A_left, B_left)
                right_min = min(A_right, B_right)

                if total % 2:
                    return left_max
                
                return (left_max + right_min) / 2
            
            

    
    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
