"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 对称二叉树
Link: https://leetcode.cn/problems/symmetric-tree/
Tags: Binary Tree, DFS, Recursion, Divide and Conquer
Approach: Recursive DFS (Mirror Subtree Comparison)
Time Complexity: O(n)
Space Complexity: O(h), O(n) in the worst case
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
    def isSymmetric(self, root: TreeNode | None) -> bool:

        def dfs(p: TreeNode | None, q: TreeNode | None) -> bool:
            if p is None or q is None:
                return p is q

            return p.val == q.val and dfs(p.left, q.right) and dfs(p.right, q.left)

        return dfs(root.left, root.right) if root else True

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
