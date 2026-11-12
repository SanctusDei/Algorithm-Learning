"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 除了自身以外数组的乘积
Link: https://leetcode.cn/problems/product-of-array-except-self/description/?envType=study-plan-v2&envId=top-100-liked
**Tags:** Array, Prefix Product, Suffix Product

**Approach:**

使用前缀积和后缀积解决问题，避免使用除法。

1. 初始化结果数组 `ans`，长度为 n，所有元素初始化为 1。
2. 从左向右遍历，使用 `prefix` 记录当前位置左侧所有元素的乘积，并将其存入 `ans[i]`。
3. 从右向左遍历，使用 `suffix` 记录当前位置右侧所有元素的乘积，将其乘入 `ans[i]`。
4. 返回结果数组。

通过复用结果数组存储前缀积，只需要额外使用两个变量 `prefix` 和 `suffix`，无需创建额外的前缀积、后缀积数组。

**Time Complexity:** (O(n))，需要进行两次线性遍历。

**Space Complexity:** (O(1))，不计算输出数组所占空间。

"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        n = len(nums)
        pre_ = [1] * (n + 1)
        rev_ = [1] * (n + 1)
        ans = []
        for i in range(1, n+1):
            pre_[i] = pre_[i-1] * nums[i-1]
            rev_[i] = rev_[i-1] * nums[n-i]
        for i in range(n):
            ans.append(pre_[i] * rev_[n-i-1])
        return ans 

    def productExceptSelf2(self, nums: list[int]) -> list[int]:
        """前缀积 + 后缀积 O(1)"""
        ans = [1] * n
        prefix = 1
        
        # 前缀积
        # nums = [1, 2, 3, 4]
        #  ans = [1, 1, 2, 6]
        # ans[i]保存当前位置左边所有元素的乘积
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]
        
        # 后缀积
        # nums = [1, 2, 3, 4]
        # suffix 保存所有当前位置右侧元素的乘积
        suffix = 1
        for i in range(n-1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans

    def solve(self) -> None:
        nums1 = [1, 2, 3, 4]
        nums2 = [-1, 1, 0, -3, 3]
        
        print(self.productExceptSelf(nums1))
        print(self.productExceptSelf(nums2))
        
        print(self.productExceptSelf(nums1))
        print(self.productExceptSelf(nums2))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
