"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树的最大深度
Link: https://leetcode.cn/problems/maximum-depth-of-binary-tree/
Tags: Binary Tree, DFS, Recursion, Divide and Conquer
Approach: Bottom-Up Recursive DFS (Postorder Traversal)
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
    def maxDepth(self, root: TreeNode | None) -> int:

        def depth(root: TreeNode | None) -> int:

            if not root:
                return 0

            left_h = depth(root.left)
            right_h = depth(root.right)

            return max(left_h, right_h) + 1

        return depth(root)

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
