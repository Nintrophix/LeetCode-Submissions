class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        solutions = []
        board = [["."] * n for _ in range(n)]
        cols = set()
        pos_diags = set()  # row + col
        neg_diags = set()  # row - col

        def backtrack(row: int) -> None:
            if row == n:
                solutions.append(["".join(r) for r in board])
                return

            for col in range(n):
                if col in cols or (row + col) in pos_diags or (row - col) in neg_diags:
                    continue

                board[row][col] = "Q"
                cols.add(col)
                pos_diags.add(row + col)
                neg_diags.add(row - col)

                backtrack(row + 1)

                board[row][col] = "."
                cols.remove(col)
                pos_diags.remove(row + col)
                neg_diags.remove(row - col)

        backtrack(0)
        return solutions
            