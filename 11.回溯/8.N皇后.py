"""
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 51. N-Queens
Link: https://leetcode.cn/problems/n-queens/
Tags: Backtracking, Array, Hash Set, Pruning
Approach:
    1. Backtracking + Linear Search
    2. Backtracking + State Optimization
    3. Backtracking + Hash Set

Time Complexity:
    Solution 1: O(n^2 * n! + k * n^2)
    Solution 2: O(n^2 * n! + k * n^2)
    Solution 3: O(n * n! + k * n^2)

Space Complexity:
    Solution 1: O(n^2)
    Solution 2: O(n)
    Solution 3: O(n)

Note:
    k is the number of valid solutions.
    Space complexity excludes the output space.
"""


class Solution:

    def solveNQueens1(self, n: int) -> list[list[str]]:
        """Backtracking + Linear Search"""

        ans: list[list[str]] = []
        path: list[str] = []
        rows: list[int] = []

        def is_valid(pos: int) -> bool:
            curr_row = len(rows)

            for row, col in enumerate(rows):
                if pos == col or abs(pos - col) == curr_row - row:
                    return False

            return True

        def f(row: int) -> None:

            if row == n:
                ans.append(path.copy())
                return

            for col in range(n):

                if not is_valid(col):
                    continue

                temp = ["."] * n
                temp[col] = "Q"

                rows.append(col)
                path.append("".join(temp))

                f(row + 1)

                path.pop()
                rows.pop()

        f(0)
        return ans

    def solveNQueens2(self, n: int) -> list[list[str]]:
        """Backtracking + State Optimization"""

        ans: list[list[str]] = []
        path: list[int] = []

        def is_valid(pos: int) -> bool:
            curr_row = len(path)

            for row, col in enumerate(path):
                if pos == col or abs(pos - col) == curr_row - row:
                    return False

            return True

        def f(row: int) -> None:

            if row == n:
                ans.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in path
                ])
                return

            for col in range(n):

                if not is_valid(col):
                    continue

                path.append(col)

                f(row + 1)

                path.pop()

        f(0)
        return ans

    def solveNQueens3(self, n: int) -> list[list[str]]:
        """Backtracking + Hash Set"""

        ans: list[list[str]] = []
        path: list[int] = []

        cols: set[int] = set()
        diag1: set[int] = set()
        diag2: set[int] = set()

        def f(row: int) -> None:

            if row == n:
                ans.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in path
                ])
                return

            for col in range(n):

                d1 = row - col
                d2 = row + col

                if col in cols or d1 in diag1 or d2 in diag2:
                    continue

                path.append(col)
                cols.add(col)
                diag1.add(d1)
                diag2.add(d2)

                f(row + 1)

                path.pop()
                cols.remove(col)
                diag1.remove(d1)
                diag2.remove(d2)

        f(0)
        return ans

    def solve(self) -> None:

        test_cases = [1, 2, 3, 4, 8]
        expected_counts = [1, 0, 0, 2, 92]

        for n, expected in zip(test_cases, expected_counts):

            ans1 = self.solveNQueens1(n)
            ans2 = self.solveNQueens2(n)
            ans3 = self.solveNQueens3(n)

            assert ans1 == ans2 == ans3
            assert len(ans3) == expected

            print(f"n = {n}, solutions = {len(ans3)}, PASS")


if __name__ == "__main__":
    solution = Solution()
    solution.solve()
