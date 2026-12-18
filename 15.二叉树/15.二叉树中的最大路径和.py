"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树中的最大路径和
Link: https://leetcode.cn/problems/binary-tree-maximum-path-sum/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Binary Tree, DFS, Dynamic Programming
Approach: Tree DP, Postorder Traversal
Time Complexity: O(n)
Space Complexity: O(h), worst case O(n)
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
    def maxPathSum(self, root: TreeNode | None) -> int:

        ans = float("-inf")

        def dfs(node: TreeNode | None) -> int:

            nonlocal ans

            if not node:
                return 0

            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)

            ans = max(ans, left + right + node.val)

            return node.val + max(left, right)

        dfs(root)
        return ans

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
