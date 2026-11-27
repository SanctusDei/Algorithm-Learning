"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最长有效括号
Link: https://leetcode.cn/problems/longest-valid-parentheses/description/?envType=study-plan-v2&envId=top-100-liked
Tags: String, Stack

Approach:
使用栈维护未匹配括号的下标，利用未匹配括号确定
连续有效括号子串的左边界。

初始化 stack = [-1]，表示字符串开始前的虚拟边界。

从左向右遍历字符串，考虑三种情况：
1. 遇到左括号：将当前下标入栈，等待后续匹配。
2. 遇到右括号，匹配成功：弹出左括号下标，
   此时栈顶为最近的未匹配括号位置，使用
   i - stack[-1] 计算当前有效子串长度，并更新答案。
3. 遇到右括号，匹配失败：将当前下标入栈，
   作为新的边界，阻断前后有效子串的连续性。

遍历结束后，返回记录的最大有效子串长度。

Time Complexity: O(n)
每个字符仅遍历一次，每个下标最多入栈、出栈一次。

Space Complexity: O(n)
最坏情况下，所有字符均为左括号，栈需要存储全部下标。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        """stack"""
        stack = [-1]            
        ans = 0

        for i, char in enumerate(s):
            if char == "(":
                stack.append(i)
            else:
                stack.pop()

                if not stack:
                    stack.append(i)
                else:
                    ans = max(ans, i - stack[-1])

        return ans


    def solve(self) -> None:
        s1 = ")"
        s2 = ")()())"
        s3 = "(()))(((())))"
        print(self.longestValidParentheses(s1))
        print(self.longestValidParentheses(s2))
        print(self.longestValidParentheses(s3))

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
