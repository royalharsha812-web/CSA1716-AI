N = 8

def is_safe(board, row, col):

    for c in range(col):
        if board[row][c] == 1:
            return False

    r, c = row, col
    while r >= 0 and c >= 0:
        if board[r][c] == 1:
            return False
        r -= 1
        c -= 1

    r, c = row, col
    while r < N and c >= 0:
        if board[r][c] == 1:
            return False
        r += 1
        c -= 1

    return True

def solve_queens(board, col):

    if col == N:
        return True

    for row in range(N):
        if is_safe(board, row, col):
            board[row][col] = 1

            if solve_queens(board, col + 1):
                return True

            board[row][col] = 0

    return False

def print_board(board):
    for row in board:
        print(" ".join("Q" if x else "." for x in row))

board = [[0 for _ in range(N)] for _ in range(N)]

if solve_queens(board, 0):
    print("Solution:")
    print_board(board)
else:
    print("No solution exists")
    
