"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 无重复字符的最长子串
Link: https://leetcode.cn/problems/longest-substring-without-repeating-characters/?envType=study-plan-v2&envId=top-100-liked
Tags: 滑动窗口 哈希表 字符串

Approach: 采用滑动窗口 + 哈希表，右指针逐字符遍历，哈希表记录字符最近出现的位置，遇到重复字符时将左指针向右跳跃（不回退），
          并持续更新无重复子串的最大长度。

Time Complexity: O(n):右指针 end 从左到右遍历字符串，每个字符只访问一次，共n次。
                      哈希表 pos 的查找、插入和更新操作，平均时间复杂度均为O(1)。
                      左指针 start 通过 max() 直接跳跃，不需要重复遍历。
Space Complexity: O(min(n, k)):使用哈希表 pos 记录每个字符最近一次出现的位置。
                               每种字符最多存储一条记录。
                               假设字符串长度为 n，字符集大小为 k，则最多存储 min(n,k) 个键值对。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def solve(self, s: str) -> int:
        n = len(s)
        ans = 0
        pos = {}
        if n == 0:
            return 0
        start = 0
        end = 0
        while end < n: 
            if s[end] in pos:
                start = max(start, pos[s[end]] + 1)
            pos[s[end]] = end
            ans = max(ans, end - start + 1) 
            end += 1
        return ans

if __name__ == "__main__":
    solution = Solution()
    print(solution.solve("bbbb"))
    print(solution.solve("abcabcbb"))
    print(solution.solve("pwwkew"))
    print(solution.solve("d"))
    print(solution.solve("ccbbcc"))
    print(solution.solve("aaaac"))
    
