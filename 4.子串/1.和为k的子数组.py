"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 和为K的子数组
Link:https://leetcode.cn/problems/subarray-sum-equals-k/description/?envType=study-plan-v2&envId=top-100-liked
Tags: 数组 哈希表 前缀和

Approach:
使用前缀和 + 哈希表。遍历数组，维护当前前缀和，
利用 prefix - k 查找之前出现过的前缀和，
将其出现次数累加到答案中，并更新当前前缀和的出现次数。

Time Complexity: O(n)，遍历数组一次，哈希表查询和更新平均为 O(1)。
Space Complexity: O(n)，哈希表最多存储 O(n) 个不同的前缀和。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def solve(self, nums: list[int], k:int) -> int:

        tol = []
        temp = 0
        for num in nums:
            temp += num
            tol.append(temp)

        groups = defaultdict(list)
        groups[0].append(-1)

        ans = 0

        for i, prefix in enumerate(tol):
            
            target = prefix - k

            ans += len(groups[target])

            groups[prefix].append(i)

        return ans

        
    def solve2(self, nums: list[int], k:int) -> int:

        """前缀和 + 哈希表计数"""
        prefix_count = defaultdict(int)

        prefix_count[0] = 1

        prefix = 0
        ans = 0

        for num in nums:
            prefix += num

            target = prefix - k

            ans += prefix_count[target]

            prefix_count[prefix] += 1

        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.solve([1,1,1], 2))
    print(solution.solve([1,2,3], 3))
    print(solution.solve([1], 1))
    print(solution.solve([1], 0))
    print(solution.solve([-1, -1, 1],0))
    
    print(solution.solve2([1,1,1], 2))
    print(solution.solve2([1,2,3], 3))
    print(solution.solve2([1], 1))
    print(solution.solve2([1], 0))
    print(solution.solve2([-1, -1, 1],0))

