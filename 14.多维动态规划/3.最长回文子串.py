"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最长回文子串
Link: https://leetcode.cn/problems/longest-palindromic-substring/?envType=study-plan-v2&envId=top-100-liked
Tags: String, Two Pointers
Approach: Expand Around Center
Time Complexity: O(n^2)
Space Complexity: O(n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def longestPalindrome(self, s: str) -> str:

        n = len(s)

        def isPalind(i: int, j: int) -> str:

            fi = fj = -1
            while i >= 0 and j < n:
                if s[i] == s[j]:
                    i -= 1
                    j += 1
                    fi = i + 1
                    fj = j - 1
                else:
                    return s[fi : fj + 1] if fi != -1 else ""

            return s[fi : fj + 1] if fi != -1 else ""

        ans = ""

        for i in range(n):
            ji_str = isPalind(i, i)

            ou_str = isPalind(i, i + 1)

            if len(ji_str) > len(ans):
                ans = ji_str

            if len(ou_str) > len(ans):
                ans = ou_str

        return ans

    def longestPalindrome2(self, s: str) -> str:
        """中心扩展法 优化写法"""

        n = len(s)
        start = max_len = 0

        def expand(left: int, right: int) -> None:
            nonlocal start, max_len

            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1

            length = right - left - 1

            if length > max_len:
                start = left + 1
                max_len = length

        for i in range(n):
            expand(i, i)

            expand(i, i + 1)

        return s[start : start + max_len]

    def longestPalindrome3(self, s: str) -> str:
        """Manacher算法"""
        if not s:
            return ""

        t = "#" + "#".join(s) + "#"
        n = len(t)

        p = [0] * n

        center = right = 0
        best_center = max_len = 0

        for i in range(n):
            # 利用已有回文串的对称性
            if i < right:
                mirror = 2 * center - i
                p[i] = min(p[mirror], right - i)

            # 从已知回文半径的外侧继续扩展
            while (
                i - p[i] - 1 >= 0
                and i + p[i] + 1 < n
                and t[i - p[i] - 1] == t[i + p[i] + 1]
            ):
                p[i] += 1

            # 更新最右回文边界
            if i + p[i] > right:
                center = i
                right = i + p[i]

            # 记录最长回文串
            if p[i] > max_len:
                best_center = i
                max_len = p[i]

        # 将处理后的下标映射回原始字符串
        start = (best_center - max_len) // 2

        return s[start : start + max_len]

    def solve(self) -> None:

        s = "babad"
        print(self.longestPalindrome2(s))

        s = "cbbd"
        print(self.longestPalindrome(s))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
