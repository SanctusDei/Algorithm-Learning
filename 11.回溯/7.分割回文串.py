"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 分割回文串
Link: https://leetcode.cn/problems/palindrome-partitioning/description/?envType=study-plan-v2&envId=top-100-liked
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
    
    def partiton(self, s: str) -> list[list[str]]:
        n = len(s)
        ans: list[list[str]] = []
        path: list[str] = []

        def f(n: int, start: int) -> None:

            if n == 0:
                ans.append(path.copy())
                return 
            
            for i in range(1, n +1):

                sub = s[start:start+i]
                 
                if sub != sub[::-1]:
                    continue
                path.append(sub)
                f(n - i, start + i)
                path.pop()

        f(n, 0)
        return ans

    def partiton2(self, s: str) -> list[list[str]]:
        n = len(s)
        ans: list[list[str]] = []
        path: list[str] = []

        def f(start: int) -> None:

            if start == n:
                ans.append(path.copy())
                return 
            
            for end in range(start + 1, n + 1):

                sub = s[start:end]
                 
                if sub != sub[::-1]:
                    continue
                path.append(sub)
                f(end)
                path.pop()

        f(0)
        return ans
         


    def solve(self) -> None:
        s = "aab"
        print(self.partiton(s))
        s = "a"
        print(self.partiton(s))
        s = "aabaa"
        print(self.partiton2(s))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
