"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 乘积最大子数组
Link: https://leetcode.cn/problems/maximum-product-subarray/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Dynamic Programming

Approach:
由于乘以负数会使最大乘积和最小乘积发生转换，
因此同时维护两个动态规划状态：

dp_max[i]：以 nums[i] 结尾的连续子数组的最大乘积。
dp_min[i]：以 nums[i] 结尾的连续子数组的最小乘积。

对于当前位置，有三种候选情况：
1. 从当前位置重新开始，乘积为 nums[i]。
2. 延续前一个位置的最大乘积子数组。
3. 延续前一个位置的最小乘积子数组。

状态转移方程：
dp_max[i] = max(nums[i], dp_max[i-1] * nums[i],
                        dp_min[i-1] * nums[i])

dp_min[i] = min(nums[i], dp_max[i-1] * nums[i],
                        dp_min[i-1] * nums[i])

初始化 dp_max[0] = dp_min[0] = nums[0]，
最终返回 max(dp_max)。

Time Complexity: O(n)
Space Complexity: O(n)"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)

        dp_max = [0] * n
        dp_min = [0] * n

        dp_max[0] = dp_min[0] = nums[0]

        for i in range(1, n):
            candidates = (
                nums[i],
                dp_max[i-1] * nums[i],
                dp_min[i-1] * nums[i]
            )

            dp_max[i] = max(candidates)
            dp_min[i] = min(candidates)

        return max(dp_max)


    def solve(self) -> None:
        nums1 = [2, 3, -2, 4]
        nums2 = [-2, 0, -1]
        nums3 = [-3, 2, -3]
        nums4 = [-1, -1]
        nums5 = [0, 2]
        nums6 = [-3,0,1,-2]
        print(self.maxProduct(nums1))
        print(self.maxProduct(nums2))
        print(self.maxProduct(nums3))
        print(self.maxProduct(nums4))
        print(self.maxProduct(nums5))
        print(self.maxProduct(nums6))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
