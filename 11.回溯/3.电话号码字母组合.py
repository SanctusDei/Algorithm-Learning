"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 电话号码字母组合
Link: https://leetcode.cn/problems/letter-combinations-of-a-phone-number/?envType=study-plan-v2&envId=top-100-liked
Tags: Backtracking, DFS, String, Hash Table

Approach: 将每个数字对应的字母视为当前递归层的候选集合，逐层选择字符，直到构造出完整的字母组合。

Time Complexity: \(O(n \cdot 4^n)\)

Space Complexity: \(O(n^2)\)（字符串传参版本，不计答案空间）

一句话总结：回溯的本质是探索不同选择并保证状态不受其他分支干扰，而不一定需要显式地执行撤销操作。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def letterCombinations(self, digits: str) -> list[str]:
        pairs = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        ans = [] 

        def f(i:int, path:str) -> None:
            
            if i == len(digits):
                ans.append(path)
                return

            for ch in pairs[digits[i]]:

                f(i + 1, path + ch)



        f(0, "")
        return ans        
    def letterCombinations2(self, digits: str) -> list[str]:
        pairs = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        ans = [] 
        path = []

        def f(i:int) -> None:
            
            if i == len(digits):
                ans.append("".join(path))
                return

            for ch in pairs[digits[i]]:
                
                path.append(ch)

                f(i + 1)

                path.pop()



        f(0)
        return ans 
                



    def solve(self) -> None:
        print(self.letterCombinations("23"))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
