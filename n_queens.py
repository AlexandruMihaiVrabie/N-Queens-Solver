def dfs_n_queens(n):
    if n < 1:
        return []

    solutions = []

    def is_safe(board, row, col):
        for prev_row in range(row):

            prev_col = board[prev_row]

            if prev_col == col:
                return False

            if abs(prev_row - row) == abs(prev_col - col):
                return False
        return True

    def backtrack(row, current_board):
        if row == n:
            solutions.append(list(current_board))
            return

        for col in range(n):
            if is_safe(current_board, row, col):
                current_board.append(col)
                backtrack(row + 1, current_board)
                current_board.pop()

    backtrack(0, [])
    return solutions


def print_visual_boards(solutions, n):

    for i, sol in enumerate(solutions):
        print(f"--- Solution {i + 1} ---")
        for col_index in sol:
            row_display = ["."] * n

            row_display[col_index] = "Q"

            print("  ".join(row_display))
        print()


print(dfs_n_queens(1))
print(dfs_n_queens(3))
print(dfs_n_queens(4))
print(dfs_n_queens(5))

n_size = 4
results = dfs_n_queens(n_size)
print_visual_boards(results, n_size)

n_size = 5
results = dfs_n_queens(n_size)
print_visual_boards(results, n_size)
