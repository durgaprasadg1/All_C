def is_safe(board, row, col, n):
    # Check the same row on the left side.
    for j in range(col):
        if board[row][j] == 1:
            return False

    # Check upper-left diagonal.
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower-left diagonal.
    i, j = row + 1, col - 1
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve_n_queens(board, col, n):
    if col == n:
        return True

    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if solve_n_queens(board, col + 1, n):
                return True
            board[row][col] = 0  # Backtrack

    return False


def main():
    n = int(input("Enter value of N: "))
    if n <= 0:
        print("N must be a positive integer.")
        return

    board = [[0] * n for _ in range(n)]
    if solve_n_queens(board, 0, n):
        print("Solution exists:")
        for row in board:
            print(" ".join("Q" if cell else "." for cell in row))
    else:
        print("No solution exists for N =", n)


if __name__ == "__main__":
    main()
