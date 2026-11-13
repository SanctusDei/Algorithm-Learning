"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem:反转链表
Link:https://leetcode.cn/problems/reverse-linked-list/?envType=study-plan-v2&envId=top-100-liked
Tags: Linked List, Recursion, Two Pointers

Approach:
    方法一：递归
    1. 递归到链表末尾，确定新的头节点。
    2. 回溯时通过 head.next.next = head 反转指针。
    3. 断开原指针，避免形成环。
    4. 返回新的头节点。

    方法二：迭代
    1. prev 指向已反转链表的头节点。
    2. cur 指向当前待处理节点。
    3. 保存下一节点，再反转当前节点指针。
    4. 不断推进，最终返回 prev。

Time Complexity: O(n)
Space Complexity:
    Recursion: O(n)
    Iteration: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class ListNode:
    
    def __init__(self, val = 0, next = None):

        self.val = val
        self.next = next

class Solution:
    


    def reverseList(self, head: ListNode | None) -> ListNode | None:
        """递归"""
        if head is None:

            return None

        def reverse(head: ListNode) -> ListNode:
                
            
            # 递归终止条件
            if head.next is None:
                return head

            # 递归反转后续列表
            new_head = reverse(head.next)

            # 回溯时反转当前节点
            head.next.next = head
            head.next = None

            return new_head
        
        return reverse(head)

    def reverseList2(self, head: ListNode | None) -> ListNode | None:
        """迭代"""
        

        pre, cur = None, head

        # 不变式        
        # pre 指向已经反转部分的头节点
        # cur只想尚未反转部分的第一个节点
        while cur:
            
            temp = cur.next
            cur.next = pre 

            pre = cur
            cur = temp



        return pre 
            
            




            
            


 
    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
