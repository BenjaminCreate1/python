import math

# Initialize board
board = [" " for _ in range(9)]  # 0-8 positions

# Function to print board
def print_board():
    for i in range(3):
        print(board[3*i] + "|" + board[3*i+1] + "|" + board[3*i+2])
        if i < 2:
            print("-+-+-")
    print()

# Check if someone won
def check_winner(b, player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for pos in win_positions:
        if b[pos[0]] == b[pos[1]] == b[pos[2]] == player:
            return True
    return False

# Check if board is full
def is_board_full(b):
    return " " not in b

# Minimax algorithm
def minimax(b, depth, is_maximizing):
    if check_winner(b, "O"):  # AI is O
        return 1
    elif check_winner(b, "X"):  # Human is X
        return -1
    elif is_board_full(b):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth + 1, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth + 1, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score

# Find best move for AI
def best_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

# Main game loop
def play_game():
    print("Positions are numbered 0-8 as follows:")
    print("0|1|2\n-+-+-\n3|4|5\n-+-+-\n6|7|8\n")
    print_board()

    while True:
        # Human move
        human_move = int(input("Enter your move (0-8): "))
        if board[human_move] != " ":
            print("Invalid move! Try again.")
            continue
        board[human_move] = "X"
        print_board()

        if check_winner(board, "X"):
            print("You win!")
            break
        elif is_board_full(board):
            print("It's a tie!")
            break

        # AI move
        ai = best_move()
        board[ai] = "O"
        print("AI moves:")
        print_board()

        if check_winner(board, "O"):
            print("AI wins!")
            break
        elif is_board_full(board):
            print("It's a tie!")
            break

# Start the game
play_game()
