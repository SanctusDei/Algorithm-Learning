"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 单词搜索
Link: https://leetcode.cn/problems/word-search/description/?envType=study-plan-v2&envId=top-100-liked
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
    def exist(self, board: list[list[str]], word: str) -> bool:

        m, n = len(board), len(board[0])

        directions = (
            (-1, 0),  # 上
            (1, 0),  # 下
            (0, -1),  # 左
            (0, 1),  # 右
        )

        def dfs(row: int, col: int, i: int) -> bool:

            if board[row][col] != word[i]:
                return False
            
            if i == len(word) - 1:
                return True

            ch = board[row][col]
            board[row][col] = "#"

            for dx, dy in directions:

                x, y = row + dx, col + dy

                if 0 <= x < m and 0 <= y < n:

                    if dfs(x, y, i + 1):
                        board[row][col] = ch
                        return True

            board[row][col] = ch
            return False

        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True
                
        return False

    def solve(self) -> None:
        board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
        word = "ABCCED"
        print(self.exist(board, word))
        
        board = [['A','B','C','E'],['S','F','C','S'],['A','D','E','E']]
        word = "SEE"
        print(self.exist(board, word))
        
        board = [['A','B','C','E'],['S','F','C','S'],['A','D','E','E']]
        word = "ABCB"
        print(self.exist(board, word))

        board = [["C","A","A"],["A","A","A"],["B","C","D"]]
        word = "AAB"
        print(self.exist(board, word))
        

if __name__ == "__main__":
    solution = Solution()
    solution.solve()
