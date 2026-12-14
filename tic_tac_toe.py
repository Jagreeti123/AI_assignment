
def print_board(board):
    print()
    for i in range(3):
        print(" | ".join(board[i]))
        if i < 2:
            print("---------")
    print()


def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True

        if all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    player = "X"

    for turn in range(9):
        print_board(board)

        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))

        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Invalid position!")
            continue

        if board[row][col] != " ":
            print("Position already occupied!")
            continue

        board[row][col] = player

        if check_winner(board, player):
            print_board(board)
            print(player, "wins!")
            return

        player = "O" if player == "X" else "X"

    print_board(board)
    print("It's a draw!")


tic_tac_toe()
