"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 缺失的第一个正数
Link: https://leetcode.cn/problems/first-missing-positive/?envType=study-plan-v2&envId=top-100-liked
**Tags:** Array, Hash Table, In-place Algorithm, Index Placement

**Approach:**

使用原地哈希（Index Placement）思想，将数组中的每个有效正整数放到对应的位置。

1. 对于长度为 n 的数组，数字 x 的正确位置是 `nums[x - 1]`。
2. 遍历数组，如果当前数字满足 `1 <= nums[i] <= n`，并且它尚未处于正确位置，则将其交换到 `nums[nums[i] - 1]`。
3. 使用 while 循环持续交换，直到当前数字超出有效范围，或者已经位于正确位置。
4. 再次遍历数组，找到第一个满足 `nums[i] != i + 1` 的位置，返回 `i + 1`。
5. 如果所有位置都正确，则返回 `n + 1`。

**Time Complexity:** O(n)，虽然使用嵌套循环，但每次有效交换都会使一个数字到达最终正确位置，总交换次数不超过 n。

**Space Complexity:** O(1)，直接修改原数组，只使用常数级额外空间。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def firstMissingPositive(self, nums: list[int]) -> int:
        """快排O(nlog(n))"""
        nums = sorted(set(nums))
        min_pos = 1
        for num in nums:
            if num <= 0:
                continue
            if num == min_pos:
                min_pos += 1
                continue
            break

        return min_pos
    
    def firstMissingPositive2(self, nums: list[int]) -> int:
        """让数字回到它应该在的地方"""
        
        n = len(nums)

        # 第一阶段: 将数字放到正确的位置
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]

        # 第二阶段: 寻找第一个位置不正确的数字
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1


    def solve(self) -> None:
        nums1 = [100000,3,4000,2,15,1]
        nums2 = [3, 4, -1, 1]
        nums3 = [7, 8, 9, 11, 12]
        nums4 = [0, 2, 2, 1, 1] 
        print(self.firstMissingPositive(nums1))
        print(self.firstMissingPositive(nums2))
        print(self.firstMissingPositive(nums3))
        print(self.firstMissingPositive(nums4))

        print(self.firstMissingPositive2(nums1))
        print(self.firstMissingPositive2(nums2))
        print(self.firstMissingPositive2(nums3))
        print(self.firstMissingPositive2(nums4))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
