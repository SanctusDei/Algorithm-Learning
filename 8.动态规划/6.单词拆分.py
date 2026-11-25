"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 单词拆分
Link: https://leetcode.cn/problems/word-break/?envType=study-plan-v2&envId=top-100-liked
Tags: String, Dynamic Programming, Hash Table

Approach:
    1. 定义 dp[i] 表示字符串 s 的前 i 个字符能否由字典
       中的单词拼接而成，初始化 dp[0] = True。

    2. 将 wordDict 转换为哈希集合，提高单词查询效率，
       同时提取所有不同的单词长度并进行升序排序。

    3. 枚举字符串前缀的结束位置 i，再枚举候选单词长度
       length：
       - 若 length > i，直接结束内层循环。
       - 若 dp[i-length] 为 False，跳过当前长度。
       - 若子串 s[i-length:i] 存在于字典中，则说明当前
         前缀可以成功拼接，令 dp[i] = True 并结束内层循环。

    4. 最终返回 dp[n]，表示整个字符串能否由字典中的
       单词拼接而成。

Time Complexity: O(S + k log k + nkL)
Space Complexity: O(n + m + L)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class Solution:

    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n = len(s) 
        dp = [False] * (n + 1)
        dp[0] = True
        word_set = set(wordDict)

        wordlen = sorted({len(word) for word in word_set})
        
        for i in range(1, n + 1):

            for word_l in wordlen:
                
                if word_l > i:
                    break
                if dp[i - word_l] and s[i-word_l: i] in wordDict:
                    dp[i] = True
                    break
        
        return dp[n]
    
    def wordBreak2(self, s: str, wordDict: list[str]) -> bool:
        """dfs"""

        n = len(s)

        @cache 
        def dfs(i: int) -> bool:
            if i == n:
                return True

            for word in wordDict:
                if s.startswith(word, i):
                    if dfs(i + len(word)):
                        return True

            return False

        return dfs(0)
            



    def solve(self) -> None:
        s1 = "abcd"
        wordDict1 = ["a", "b", "abc" ,"cd"]
        print(self.wordBreak(s1, wordDict1))
        
        s2 = "applepenapple"
        wordDict2 = ["apple" ,"pen"]
        print(self.wordBreak(s2, wordDict2))
        
        s3 = "catsandog"
        wordDict3 = ["cats", "dog", "sand", "and", "cat"]
        print(self.wordBreak(s3, wordDict3))       

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
    
