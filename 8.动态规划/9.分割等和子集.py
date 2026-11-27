"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 分割等和子集
Link: https://leetcode.cn/problems/partition-equal-subset-sum/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Dynamic Programming, 0-1 Knapsack

Approach:
将分割等和子集问题转化为 0-1 背包问题，
背包容量为数组元素总和的一半，
每个元素的重量和价值均为其自身数值。

定义 dp[j] 为背包容量为 j 时能够获得的最大元素和。
对于每个元素，分别考虑选择和不选择两种情况。

状态转移方程：
dp[j] = max(dp[j], dp[j-num] + num)

采用一维滚动数组优化空间，并逆序遍历背包容量，
确保每个元素最多被选择一次。

最终判断 dp[target] 是否等于 target。

Time Complexity: O(n * S)
Space Complexity: O(S)

其中 n 为数组长度，S 为数组元素总和。"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def canPartition(self, nums: list)  -> bool:
        
        tol = sum(nums)

        if tol % 2 != 0:
            return False
        target = tol // 2
        dp = [0] * (target + 1)

        for num in nums:

            for j in range(target, num-1, -1):
                dp[j] = max(dp[j], dp[j-num] + num)

        return dp[target] == target
        
    def canPartition2(self, nums: list) -> bool:
        """dp[j] 表示是否能够选择若干个已经遍历的元素，使其元素和恰好为j"""
         
        tol = sum(nums)

        if tol % 2 != 0:
            return False
        target = tol // 2
        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:

            for j in range(target, num-1, -1):
                dp[j] = dp[j] or dp[j-num]

        return dp[target]

    def solve(self) -> None:
        nums1 = [1, 5, 11, 5]
        nums2 = [1, 2, 3, 5]

        print(self.canPartition(nums1))
        print(self.canPartition(nums2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()

