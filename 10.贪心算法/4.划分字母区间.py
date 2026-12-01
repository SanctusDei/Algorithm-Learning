"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 划分字母区间
Link: https://leetcode.cn/problems/partition-labels/description/?envType=study-plan-v2&envId=top-100-liked
Tags:
Approach:
Time Complexity: O()
Space Complexity: O()
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def partitionLabels(self, s: str) -> list[int]:
        ans = []
        maps= {}
        for i,ch in enumerate(s):
            if ch not in maps:
                start = end = i
                maps[ch] = [start, end]
            maps[ch][1] = i
        last_start = fathest = 0
        for start, end in  maps.values():

            if start > fathest:
                ans.append(fathest - last_start + 1)
                last_start = start
                                
            fathest = max(fathest, end)
            
        ans.append(fathest - last_start + 1) 
        return ans 
    def partitionLabels2(self, s: str) -> list[int]:
        last = {ch: i for i, ch in enumerate(s)}

        ans = []
        start = farthest = 0

        for i, ch in enumerate(s):

            farthest = max(farthest, last[ch])

            if i == farthest:
                ans.append(farthest - start + 1)
                start = i + 1

        return ans
                
    def solve(self) -> None:
        s1 = "ababcbacadefegdehijhklij"
        s2 = "eccbbbbdec"
        s3 = "aaaa"
        s4 = "a"
        print(self.partitionLabels(s1))
        print(self.partitionLabels(s2))
        print(self.partitionLabels(s3))
        print(self.partitionLabels(s4))

if __name__ == "__main__":

    solution = Solution()
    solution.solve()
