"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 滑动窗口最大值
Link: https://leetcode.cn/problems/sliding-window-maximum/description/?envType=study-plan-v2&envId=top-100-liked
ags: Array, Sliding Window, Monotonic Queue, Deque

Approach:

使用双端队列 deque 存储数组下标，并维护一个单调递减队列。

遍历数组，首先删除队头已经超出当前窗口范围的下标。

将当前元素与队尾元素比较。如果当前元素大于等于队尾元素，就不断弹出队尾，保证队列对应的元素单调递减。

将当前元素的下标加入队尾。

当窗口大小达到 k 时，队头下标对应的元素就是当前窗口的最大值，将其加入结果数组。

Time Complexity: O(n)

每个元素最多入队一次、出队一次，因此虽然存在 while 循环，总时间复杂度仍为 (O(n))。

Space Complexity: O(k)

双端队列最多存储 k 个下标，因此辅助空间复杂度为 (O(k))。如果计入返回的结果数组，总空间复杂度为 (O(n))
。"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        """暴力搜索"""
        answer = [max(nums[i:i+k]) for i in range(len(nums) - k + 1)]
        
        return answer

    def maxSlidingWindow2(self, nums: list[int], k: int) -> list[int]:
        """单调队列"""

        q = deque()
        ans = []

        for i, x in enumerate(nums):
            # 1. 删除过期元素
            if q and q[0] <= i - k:
                q.popleft()

            # 2. 维护单调递减队列
            while q and nums[q[-1]] <= x:
                q.pop()

            # 3. 加入当前元素下标
            q.append(i)

            # 4. 记录窗口最大值
            if i >= k-1:
                ans.append(nums[q[0]])
            
        return ans


    def solve(self) -> None:
        nums1 = [1, 3, -1, -3, 5, 3, 6, 7]
        k1 = 3
        nums2 = [1]
        k2 = 1

        answer1 = self.maxSlidingWindow2(nums1, k1)
        answer2 = self.maxSlidingWindow2(nums2, k2)

        print(answer1)
        print(answer2)
        


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
