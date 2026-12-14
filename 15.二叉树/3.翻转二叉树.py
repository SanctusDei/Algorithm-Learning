"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 翻转二叉树
Link: https://leetcode.cn/problems/invert-binary-tree/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Binary Tree, DFS, Recursion, Divide and Conquer
Approach: Recursive DFS (Postorder Traversal, In-place Modification)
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
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:

        def _invert(root: TreeNode | None) -> None:

            if not root:
                return

            _invert(root.left)

            _invert(root.right)

            root.left, root.right = root.right, root.left

        _invert(root)

        return root

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
