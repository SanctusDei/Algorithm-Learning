"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 打家劫舍
Link: https://leetcode.cn/problems/house-robber/description/?envType=study-plan-v2&envId=top-100-liked
Tags: 数组, 动态规划
Approach: 动态规划 + 空间优化（滚动变量）。定义状态为截至当前房屋能偷窃到的最大金额，每次仅依赖前两个状态（偷当前房屋 prev2 + num 或跳过当前房屋 prev1），用双变量滚动更新替代 DP 数组。
Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def rob(self, nums: list[int]) -> int: 
        length = len(nums)

        if length == 1:
            return nums[0]
        if length == 2:
            return max(nums[0], nums[1])

        dp = [1]*length 
        dp[0] = nums[0]
        dp[1] = nums[1]

        for i in range(2, length):
            dp[i] = max(dp[j] for j in range(i-1)) + nums[i] 
        return max(dp[-1], dp[-2]) 
    
    def rob2(self, nums: list[int]) -> int:
        prev1 = prev2 = 0

        for num in nums:
            current = max(prev1, prev2 + num)
            prev2 = prev1
            prev1 = current
        return prev1

    def solve(self) -> None:
        nums1 = [1, 2, 3, 1]
        nums2 = [2, 7, 9, 3, 1]
        
        print(self.rob(nums1))
        print(self.rob(nums2))

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
