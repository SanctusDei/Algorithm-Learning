"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 括号生成
Link: https://leetcode.cn/problems/generate-parentheses/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Backtracking, DFS, Pruning

Approach:
维护已使用的左右括号数量，通过回溯枚举合法序列。
当 left < n 时可以添加左括号；
当 right < left 时可以添加右括号。
通过递归前剪枝保证每个搜索状态合法。

Time Complexity: O(4^n / sqrt(n))
Space Complexity: O(n)"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        ans: list[str] = []
        path:list[str] = []
        s = ["(", ")"]

        def f(left:int, right:int) -> None:

            if right > left:
                return

            if left == n and right == n:
                ans.append("".join(path))
                return 
    
            for ch in s:
                path.append(ch)
                if ch == "(" and left < n:
                    f(left + 1, right)
                if ch == ")" and right < n:
                    f(left, right + 1)
                path.pop()
                
        f(0, 0)       
        return ans
    def generateParenthesis(self, n: int) -> list[str]:

        ans: list[str] = []
        path:list[str] = []
        s = ["(", ")"]

        def f(left:int, right:int) -> None:

            if left == n and right == n:
                ans.append("".join(path))
                return 
    
            if left < n:
                path.append("(")
                f(left + 1, right)
                path.pop()

            if right < left:
                path.append(")")
                f(left, right + 1)
                path.pop()

        f(0, 0)       
        return ans

    def solve(self) -> None:
        n1 = 3
        n2 = 8
        print(self.generateParenthesis(n1))
        print(self.generateParenthesis(n2))



if __name__ == "__main__":
    solution = Solution()
    solution.solve()
