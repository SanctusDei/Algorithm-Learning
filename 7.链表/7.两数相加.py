"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 两数相加
Link: https://leetcode.cn/problems/add-two-numbers/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Linked List, Math, Simulation, Two Pointers
Approach: Iteration with Dummy Node and Carry
Time Complexity: O(max(m, n))
Space Complexity: O(1) (excluding the output linked list)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:

        def dfs(l1, l2, carry):
            if not l1 and not l2 and not carry:
                return None

            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            carry, val = divmod(x + y + carry, 10)

            return ListNode(
                val, dfs(l1.next if l1 else None, l2.next if l2 else None, carry)
            )

        return dfs(l1, l2, 0)

    def addTwoNumbers2(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:

        dummy = ListNode()
        cur = dummy
        carry = 0

        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            carry, val = divmod(x + y + carry, 10)

            cur.next = ListNode(val)
            cur = cur.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
