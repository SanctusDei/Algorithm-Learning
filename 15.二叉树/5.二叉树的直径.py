"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树的直径
Link: https://leetcode.cn/problems/diameter-of-binary-tree/
Tags: Binary Tree, DFS, Recursion, Tree DP
Approach: Bottom-Up DFS (Postorder Traversal, Global Maximum)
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
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:

        ans = 0

        def dfs(root: TreeNode | None) -> int:
            nonlocal ans

            if not root:
                return 0

            left_h = dfs(root.left)
            right_h = dfs(root.right)

            ans = max(ans, left_h + right_h)

            return max(left_h, right_h) + 1

        dfs(root)

        return ans

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
