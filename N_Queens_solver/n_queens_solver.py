# N-Queens Solver using Backtracking

def print_board(board):
    """
    Prints the chessboard with queens (Q) and empty cells (.)
    """
    for row in board:
        print(" ".join("Q" if x else "." for x in row))
    print("\n")


def is_safe(board, row, col, n):
    """
    Check if placing a queen at board[row][col] is safe
    """
    # Check this column
    for i in range(row):
        if board[i][col]:
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j]:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j]:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(board, row, n):
    """
    Backtracking function to place queens row by row
    """
    if row == n:
        print_board(board)
        return True  # found one solution

    res = False
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1  # place queen
            res = solve_n_queens(board, row + 1, n) or res
            board[row][col] = 0  # backtrack

    return res


def main():
    print("=== N-Queens Solver ===")
    n = int(input("Enter the value of N (size of the board): "))
    board = [[0 for _ in range(n)] for _ in range(n)]

    print(f"\nSolutions for {n}-Queens problem:\n")
    if not solve_n_queens(board, 0, n):
        print("❌ No solution exists")


if __name__ == "__main__":
    main()
