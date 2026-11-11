"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最大子数和
Link: https://leetcode.cn/problems/maximum-subarray/description/?envType=study-plan-v2&envId=top-100-liked
Approach:
1. 使用 cur 表示以当前元素结尾的最大连续子数组和，
   ans 表示遍历过程中找到的全局最大子数组和。

2. 对于每个元素 x，有两种选择：
   - 重新开始一个子数组：cur = x
   - 将 x 加入之前的子数组：cur = cur + x

3. 状态转移方程：
   cur = max(x, cur + x)

4. 每次更新 cur 后，使用 ans = max(ans, cur)
   维护全局最大值。

5. 遍历结束后返回 ans。

Time Complexity: O(n)
   遍历数组一次，每个元素只进行常数次操作。

Space Complexity: O(n) | O(1)
   nums[1:] 会创建一个新列表，需要 O(n) 额外空间。
   如果改用下标遍历，则辅助空间可以优化到 O(1)。

"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def maxSubArray(self, nums: list[int]) -> int:
        """动态规划"""
        n = len(nums)
        dp = [0] * n 
        dp[0] = nums[0]
        ans = dp[0]
        for i in range(1, n):
            dp[i] = max(nums[i], dp[i-1] + nums[i])
            ans = max(dp[i], ans)
        
        return ans
    
    def maxSubArray2(self, nums: list[int]) -> int:
        """动态规划: 改进版"""
        cur = ans = nums[0]

        for x in nums[1:]:
            cur = max(x, cur + x)
            ans = max(cur, ans)

        return ans
    
    def solve(self) -> None:
        
        nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        nums2 = [1]
        nums3 = [5, 4, -1, 7 ,8]

        print(self.maxSubArray(nums1))
        print(self.maxSubArray(nums2))
        print(self.maxSubArray(nums3))



if __name__ == "__main__":
    solution = Solution()
    solution.solve()
