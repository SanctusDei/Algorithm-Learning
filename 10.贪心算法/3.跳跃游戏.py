"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 跳跃游戏
Link: https://leetcode.cn/problems/jump-game-ii/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Array, Greedy, Implicit BFS

Approach:
维护当前跳跃的覆盖边界 current_end 和下一次跳跃
能够到达的最远位置 farthest。当遍历到当前边界时，
更新覆盖范围并增加跳跃次数，直到覆盖终点。

Time Complexity: O(n)
Space Complexity: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def jump(self, nums: list[int]) -> int:

        n = len(nums)
        farthest= 0 
        current_end = 0
        jump = 0

        for i in range(n - 1):
         
            farthest = max(farthest, i+nums[i])
            if i == current_end: 
                current_end = farthest
                jump += 1

        return jump 

    def solve(self) -> None:

        nums1 = [2, 3, 1, 1, 4]
        nums2 = [2, 1]
        nums3 = [0]
        
        print(self.jump(nums1))
        print(self.jump(nums2))
        print(self.jump(nums3))


if __name__ == "__main__":

    solution = Solution()
    solution.solve()
