"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 回文链表
Link: https://leetcode.cn/problems/palindrome-linked-list/description/?envType=study-plan-v2&envId=top-100-liked

Tags: Linked List, Array, Two Pointers

Approach:
    方法一：数组 + 双指针
    1. 遍历链表，将所有节点值存入数组。
    2. 左右指针分别从数组两端开始比较。
    3. 如果对应元素不相等，返回 False。
    4. 如果所有对称位置都相等，返回 True。

    方法二：快慢指针 + 原地反转
    1. 利用快慢指针找到前半部分末尾。
    2. 原地反转链表后半部分。
    3. 从两端开始逐个比较节点值。
    4. 恢复链表结构并返回比较结果。

Time Complexity:
    Array: O(n)
    Reverse: O(n)

Space Complexity:
    Array: O(n)
    Reverse: O(1)
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf

class ListNode:
    def __init__(self, val = 0, next=None):
        self.val = val
        self.next = next

class Solution:
    
    def isPalindrome(self, head: ListNode | None ) -> bool:
        
        val_l = []
        q = head
        
        while q:
            val_l.append(q.val)
            q = q.next

        n = len(val_l)
        
        left, right = 0, n-1
        
        # 不变量: left right 都是当前需要比较的下标
        while left <= right:
            
            # 如果相等则继续比较
            if val_l[left] == val_l[right]:
                left += 1
                right -= 1
            # 如果不等
            else:
                return False
        return True
    def isPalindrome2(self, head: ListNode | None ) -> bool:
        """我的优化版本"""

        vals = []
        cur = head
        
        while cur:
            vals.append(cur.val)
            cur = cur.next

        left, right = 0, len(vals) - 1

        # 不变式: 区间外的对称元素均已比较且相等
        while left < right:
            if vals[left] != vals[right]:
                return False

            left += 1
            right -= 1
        
        return True

    def isPalindrom3(self, head: ListNode | None ) -> bool:
        """快慢指针 + 原地反转"""

        if head is None or head.next is None:
            return True

        slow = fast = head

        # 找到前半部分的末尾
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 反转后半部分
        pre, cur = None, slow.next

        while cur:

            temp = cur.next
            cur.next = pre

            pre = cur
            cur = temp
        
        # 比较前半部分和反转后的后半部分
        p, q = head, pre
        ans = True

        while q:
            if p.val != q.val:
                ans = False
                break

            p = p.next
            q = q.next

        # 恢复原链表结构
        cur, pre = pre, None

        while cur:
            temp = cur.next
            cur.next = pre

            pre = cur
            cur = temp
        slow.next = pre

        return ans




       
        
                



        
        


    def solve(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
