"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 二叉树的最近公共先祖
Link: https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Binary Tree, DFS, Recursion, Divide and Conquer
Approach:
    直接返回节点：遇到空节点或目标节点时直接返回。左右子树均有返回节点时，
    当前节点就是最近公共先祖。只有一侧返回节点时，将该节点向上传递。题目保证两个目标都在树中。
    布尔值写法：后序遍历判断子树是否包含任一目标。在左右子树各命中一个目标，
    或当前节点和一侧子树各命中一个目标时，记录当前节点。
Time Complexity: O(n)，其中 n 为节点数
Space Complexity: O(h)，其中 h 为树高，最坏为 O(n)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode | None, p: TreeNode, q: TreeNode
    ) -> TreeNode | None:
        if root is None or root is p or root is q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left is not None and right is not None:
            return root
        return left if left is not None else right

    def lowestCommonAncestorWithFlags(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        ans = root

        def dfs(node: TreeNode | None) -> bool:
            nonlocal ans
            if node is None:
                return False

            in_left = dfs(node.left)
            in_right = dfs(node.right)
            is_target = node is p or node is q

            if (in_left and in_right) or (is_target and (in_left or in_right)):
                ans = node
            return in_left or in_right or is_target

        dfs(root)
        return ans

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
