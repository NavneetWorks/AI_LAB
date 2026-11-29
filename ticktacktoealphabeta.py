
def check_winner(board):
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for a,b,c in win:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

def minimax(board, alpha, beta, maximizing):
    winner = check_winner(board)

    if winner == "X":
        return 1
    if winner == "O":
        return -1
    if " " not in board:
        return 0

    if maximizing:
        best = -float('inf')

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, alpha, beta, False)
                board[i] = " "

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:
        best = float('inf')

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, alpha, beta, True)
                board[i] = " "

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


board = [" "] * 9

while True:
    print("\n", board[0:3])
    print(board[3:6])
    print(board[6:9])

    pos = int(input("Enter position for X (0-8): "))

    if board[pos] != " ":
        print("Invalid move")
        continue

    board[pos] = "X"

    if check_winner(board) == "X":
        print("X wins!")
        break

    if " " not in board:
        print("Draw!")
        break

    best_score = float('inf')
    best_move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, -float('inf'),
                            float('inf'), True)
            board[i] = " "

            if score < best_score:
                best_score = score
                best_move = i

    board[best_move] = "O"

    if check_winner(board) == "O":
        print("O wins!")
        break

    if " " not in board:
        print("Draw!")
        break
