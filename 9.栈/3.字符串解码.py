"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 字符串解码
Link: https://leetcode.cn/problems/decode-string/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Stack, String

Approach:
    使用栈保存尚未处理的字符。
    遇到右括号时，依次弹出待解码字符串和重复次数，
    恢复其原始顺序，将解码结果重新压入栈中。
    利用栈的后进先出特性，实现嵌套字符串从内向外解码。
    最后拼接栈中所有字符得到结果。

Time Complexity: O(n + dL)（上界）
Space Complexity: O(n + L)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:
    
    def decodeString(self, s: str) -> str:

        stack: list[str] = []


        for ch in s:
            if ch != "]":
                stack.append(ch)
                continue 
            
            chars = []

            while stack[-1] != "[" :
                chars.append(stack.pop())
            temp_str = "".join(reversed(chars))

            stack.pop() 
            digits = []

            while stack and stack[-1].isdigit():
                digits.append(stack.pop())

            num = int("".join(reversed(digits)))

            stack.extend(temp_str * num ) 
            
        return "".join(stack)

    def decodeString2(self, s: str) -> str:
        """状态栈"""

        stack: list[tuple[str, int]] = []
        cur_num = 0
        cur_str = ""

        for ch in s:
            if ch.isdigit():
                cur_num = cur_num * 10 + int(ch)

            elif ch == "[":
                stack.append((cur_str, cur_num))
                cur_num = 0
                cur_str = ""

            elif ch == "]":
                prev_str, num = stack.pop()
                cur_str = prev_str + cur_str * num

            else:
                cur_str += ch

        return cur_str





    def solve(self) -> None:
        s1 = "3[a]2[bc]"
        s2 = "3[a2[c]]"
        s3 = "2[abc]3[cd]ef"
        s4 = "100[leetcode]"
        print(self.decodeString(s1))
        print(self.decodeString(s2))
        print(self.decodeString(s3))
        print(self.decodeString(s4))


if __name__ == "__main__":

    solution = Solution()
    solution.solve()
