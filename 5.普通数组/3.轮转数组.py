"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 轮转数组
Link: https://leetcode.cn/problems/rotate-array/?envType=study-plan-v2&envId=top-100-liked
**Tags:** Array, Two Pointers, In-place Algorithm, Array Reversal

**Approach:**

**方法一：数组倍增（Array Duplication）**
1. 计算 `k %= n`，避免无效的重复轮转。
2. 使用 `nums.extend(nums)` 将原数组复制一遍。
3. 从倍增数组中截取 `[n-k : 2*n-k]`，得到轮转后的结果。
4. 使用 `nums[:]` 修改原数组。

**Time Complexity: O(n)**

**Space Complexity: O(n)**

**方法二：切片拼接（Array Slicing）**
1. 计算 `k %= n`，得到实际轮转次数。
2. 使用 `nums[-k:]` 获取数组最后 `k` 个元素。
3. 使用 `nums[:-k]` 获取剩余的前 `n-k` 个元素。
4. 将两部分拼接，并通过 `nums[:]` 更新原数组。

**Time Complexity: O(n)**

**Space Complexity: O(n)**

**方法三：三次翻转（Three Reversals）**
1. 计算 `k %= n`，得到实际轮转次数。
2. 反转整个数组，使末尾 `k` 个元素移动到数组前部。
3. 反转前 `k` 个元素，恢复这部分元素的原始顺序。
4. 反转剩余 `n-k` 个元素，恢复另一部分元素的原始顺序。
5. 使用双指针交换元素，实现原地修改。

**Time Complexity: O(n)**

**Space Complexity: O(1)**

三次翻转仅使用常数个辅助变量，不需要额外数组，是空间复杂度最优的解法。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """数组倍增 O(n)/O(n)"""
        
        n = len(nums)
        k = k%n
        nums.extend(nums)

        nums[:] = nums[n -k : 2 * n - k]
    
    def rotate2(self, nums: list[int], k: int) -> None:
        """切片拼接O(n) / O(n)"""

        k %= len(nums)
        nums[:] = nums[-k:]+nums[:-k]
    
    def rotate3(self, nums: list[int], k: int) -> None:
        """三次反转: O(1) 空间复杂度"""

        n = len(nums)
        k %= n

        def reverse(left, right):
            """反转函数"""
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1
            
        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)


    def solve(self) -> None:

        nums1 = [1, 2, 3, 4, 5, 6, 7]
        k1 = 3

        nums2 = [-1, -100, 3, 99]
        k2 = 2

        self.rotate3(nums1, k1)
        print(nums1)
        
        self.rotate3(nums2, k2)
        print(nums2)

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
