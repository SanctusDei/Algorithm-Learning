"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 数据流的中位数
Link: https://leetcode.cn/problems/find-median-from-data-stream/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Heap, Two Heaps, Data Stream, Design

Approach:
    使用大顶堆维护较小的一半元素，
    使用小顶堆维护较大的一半元素。
    每次插入时维护两个堆的大小关系和数量平衡，
    通过堆顶元素直接计算中位数。

Time Complexity:
    addNum:     O(log n)
    findMedian: O(1)

Space Complexity: O(n)

"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush, heapreplace, heappushpop
from math import gcd, inf

class MedianFinder:

    def __init__(self):
        
        self._small: list[int] = [] # 大顶堆,存储较小的一半

        self._large: list[int] = [] # 小顶堆,存储较大的一半  
        
    def addNum(self, num: int) -> None:

        if not self._small or num <= -self._small[0]:

            heappush(self._small, -num)
        else:

            heappush(self._large, num)
        
        if len(self._small) > len(self._large) + 1:

            heappush(self._large, -heappop(self._small))

        elif len(self._large) > len(self._small):

            heappush(self._small, -heappop(self._large))
    def addNum2(self, num: int) -> None:

        if len(self._small) == len(self._large):
            heappush(self._small, -heappushpop(self._large, num))
        else:
            heappush(self._large, -heappushpop(self._small, -num))

    def findMedian(self) -> float:
        
        # 偶数
        if len(self._small) == len(self._large):

            return (-self._small[0] + self._large[0]) / 2
        
        # 奇数
        return -self._small[0]
                


 

class Solution:

    

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
