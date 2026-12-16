"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树的中序遍历
Link: https://leetcode.cn/problems/binary-tree-inorder-traversal/?envType=study-plan-v2&envId=top-100-liked
Tags: Binary Tree, DFS, Recursion, Stack
Approach: Recursive Depth-First Search (Inorder Traversal)
Time Complexity: O(n)
Space Complexity: O(h), O(n) in the worst case
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:

        self.val = val
        self.left = left
        self.right = right

    def create(self, nums: list[int]) -> TreeNode | None:
        n = len(nums)
        if not n:
            return None
        root = TreeNode(nums[0])
        q = deque([root])
        i = 1
        while i < n:
            node = q.popleft()
            if nums[i] is not None:
                node.left = TreeNode(nums[i])
                q.append(node.left)
            i += 1
            if i < n and nums[i] is not None:
                node.right = TreeNode(nums[i])
                q.append(node.right)
            i += 1

        return root


class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        """递归"""
        ans = []

        def _inorderTraversal(root: TreeNode | None) -> None:

            if not root:
                return
            _inorderTraversal(root.left)
            ans.append(root.val)
            _inorderTraversal(root.right)

        _inorderTraversal(root)

        return ans

    def inorderTraversal2(self, root: TreeNode | None) -> list[int]:
        """非递归"""

        ans: list[int] = []
        stack: list[TreeNode] = []
        node = root

        while node or stack:
            while node:
                stack.append(node)
                node = node.left

            node = stack.pop()
            ans.append(node.val)
            node = node.right

        return ans

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
