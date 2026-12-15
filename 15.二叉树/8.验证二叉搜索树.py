"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 验证二叉搜索树
Link: https://leetcode.cn/problems/validate-binary-search-tree/
Tags: Binary Tree, BST, DFS, Recursion
Approach: Top-Down Recursive DFS (Range Validation)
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
    def isValidBST(self, root: TreeNode | None) -> bool:

        def dfs(root: TreeNode | None, lower: float, upper: float) -> bool:

            if not root:
                return True

            return (
                lower < root.val < upper
                and dfs(root.left, lower, root.val)
                and dfs(root.right, root.val, upper)
            )

        return dfs(root, -inf, inf)

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
