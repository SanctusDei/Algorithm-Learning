"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 前缀树
Link: https://leetcode.cn/problems/implement-trie-prefix-tree/description/?envType=study-plan-v2&envId=top-100-liked
Tags: Trie, Hash Table, String
Approach: Trie with Hash Map and End-of-Word Marking
Time Complexity: O(L) per operation
Space Complexity: O(N)

- L：单次操作中单词或前缀的长度。
- N：所有插入单词的字符总数，共享前缀可减少实际空间占用。
"""

from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import cache, lru_cache
from heapq import heapify, heappop, heappush
from math import gcd, inf


class TrieNode:
    def __init__(self):

        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):

        self.root = TrieNode()

    def insert(self, word: str) -> None:

        node = self.root

        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()

            node = node.children[ch]

        node.is_end = True

    def search(self, word: str) -> bool:

        node = self._find(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:

        return self._find(prefix) is not None

    def _find(self, text: str) -> TrieNode | None:

        node = self.root

        for ch in text:
            if ch not in node.children:
                return None

            node = node.children[ch]

        return node


if __name__ == "__main__":
    pass
