"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 有效的括号
Link: https://leetcode.cn/problems/valid-parentheses/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Stack, Hash Table, String
Approach:
    使用栈保存尚未匹配的左括号，通过哈希表建立
    左右括号的映射关系。遇到右括号时判断是否与
    栈顶元素匹配，若匹配则出栈，否则返回 False。
    遍历结束后，若栈为空则所有括号均成功匹配。

Time Complexity: O(n)
Space Complexity: O(n)
"""


from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def isValid(self, s: str) -> bool:
        n = len(s)
        stack = []
        
        for i in range(n):

            if s[i] in ["(" , "[", "{"]:
                stack.append(s[i])

            else:
                if len(stack) == 0:
                    return False
                if (
                    (s[i] == ")" and stack[-1] == "(") or
                    (s[i] == "]" and stack[-1] == "[") or
                    (s[i] == "}" and stack[-1] == "{")
                ):
                    stack.pop()
                else:
                    return False
        if len(stack) == 0:
            return True
        return False

    def isValid2(self, s: str) -> bool:
        stack = []
        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for ch in s:
            if ch not in pairs:
                stack.append(ch)
            else:
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()

        return not stack

    def solve(self) -> None:
        s1 = "()"
        s2 = "()[]{}"
        s3 = "(]"
        s4 = "([])"
        s5 = "([)]"
        print(self.isValid(s1))
        print(self.isValid(s2))
        print(self.isValid(s3))
        print(self.isValid(s4))
        print(self.isValid(s5))


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
