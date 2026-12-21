"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 删除链表的倒数第 N 个节点
Link: https://leetcode.cn/problems/remove-nth-node-from-end-of-list/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Linked List, Two Pointers
Approach: Fixed-Gap Two Pointers with Dummy Node
Time Complexity: O(L)
Space Complexity: O(1)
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
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        if not head:
            return None

        dummy = ListNode()
        dummy.next = head

        pre, cur = dummy, head

        for _ in range(n):
            cur = cur.next

        while cur:
            cur = cur.next
            pre = pre.next

        pre.next = pre.next.next

        return dummy.next

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
