"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 排序链表
Link: https://leetcode.cn/problems/sort-list/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Linked List, Sorting, Merge Sort, Iteration
Approach: Bottom-up Merge Sort
Time Complexity: O(n log n)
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
    def sortList(self, head: ListNode | None) -> ListNode | None:
        def split(head, size):
            """截断前 size 个节点，返回剩余链表的头节点"""
            if not head:
                return None

            for _ in range(size - 1):
                if not head.next:
                    break
                head = head.next

            nxt = head.next
            head.next = None
            return nxt

        def merge(left, right, tail):
            """合并两个有序链表，返回合并后的尾节点"""
            while left and right:
                if left.val <= right.val:
                    tail.next = left
                    left = left.next
                else:
                    tail.next = right
                    right = right.next
                tail = tail.next

            tail.next = left or right

            while tail.next:
                tail = tail.next

            return tail

        # 计算链表长度
        n, cur = 0, head

        while cur:
            n += 1
            cur = cur.next

        dummy = ListNode(0, head)
        size = 1

        while size < n:
            tail, cur = dummy, dummy.next

            while cur:
                left = cur
                right = split(left, size)
                cur = split(right, size)

                tail = merge(left, right, tail)

            size *= 2

        return dummy.next

    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
