"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 合并区间
https://leetcode.cn/problems/merge-intervals/?envType=study-plan-v2&envId=top-100-liked

Tags: Array, Sorting, Intervals, Greedy

Approach:
1. 按照每个区间的左端点进行升序排序。
2. 使用 temp 维护当前正在合并的区间。
3. 遍历后续区间：
   - 如果 x[0] <= temp[1]，说明区间重叠，更新右端点为两者的最大值。
   - 否则，将当前 temp 加入结果，并使用 x 开始新区间。
4. 遍历结束后，将最后一个区间加入结果。
Time Complexity: (O(nlogn))

排序需要 (O(nlogn))，遍历合并需要 (O(n))。

Space Complexity: (O(n))

结果数组最多保存 (n) 个区间；Python 的排序实现也可能使用额外空间。Link:
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # 按第一个数字进行从小到大排序
        intervals.sort(key=lambda x: x[0])
        ans = []
        temp = intervals[0].copy()
        for x in intervals[1:]:
            if x[0] <= temp[-1]:
                temp[-1] = max(temp[-1], x[-1])
            else:
                ans.append(temp)
                temp = x.copy()
        ans.append(temp)
        return ans 


    def solve(self) -> None:

        intervals1 = [[1, 3], [2, 6], [8, 10], [15, 18]]
        intervals2 = [[1, 4], [4, 5]]
        intervals3 = [[4, 7], [1, 4]]
        intervals4 = [[1, 3]]
        
        print(self.merge(intervals1))
        print(self.merge(intervals2))
        print(self.merge(intervals3))
        print(self.merge(intervals4))

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
