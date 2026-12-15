"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树的右视图
Link: https://leetcode.cn/problems/binary-tree-right-side-view/
Tags: Binary Tree, BFS, DFS, Queue
Approach: Right-First BFS (First Node of Each Level)
Time Complexity: O(n)
Space Complexity: O(w), O(n) in the worst case
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        """bfs"""
        if not root:
            return []

        q = deque()

        q.append(root)

        ans = []

        while q:
            num = 0

            size = len(q)

            while num < size:
                node = q.popleft()

                if node.right:
                    q.append(node.right)

                if node.left:
                    q.append(node.left)

                if num == 0:
                    ans.append(node.val)

                num += 1

        return ans

    def rightSideView2(self, root: TreeNode | None) -> list[int]:
        """dfs"""
        ans: list[int] = []

        def dfs(node: TreeNode | None, depth: int) -> None:
            if node is None:
                return

            if depth == len(ans):
                ans.append(node.val)

            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)

        dfs(root, 0)
        return ans

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
