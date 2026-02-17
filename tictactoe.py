import random

def print_board(board):
    print("\n")
    print(f"{board[0]}  | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f"{board[3]}  | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f"{board[6]}  | {board[7]} | {board[8]}")
    print("\n")
    
def check_win(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], #rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], #columns
        [0, 4, 8], [2, 4, 6]             #diagonals
    ]

    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False 
    
def is_draw(board):
    return " " not in board

def ai_move(board):
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_win(board, "O"):
                return
            board[i] = " "

    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_win(board, "X"):
                board[i] = "O"
                return
            board[i] = " "

    empty_spots = [i for i in range(9) if board[i] == " "]

    if empty_spots:
        move = random.choice(empty_spots)
        board[move] = "O"

def play_game():
    board = [" "] * 9

    print("TIC TAC TOE - You (X) vs AI (O)")
    print("Positions are numbered 1-9 like this:")
    print("If you do not wish to play, press N to exit.")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    while True:
        print_board(board)

        # player move
        try:
            move = int(input("Enter your move (1-9):")) - 1

            if move > 8 or move < 0 or board[move] != " ":
                print("Invalid move. Try again. ")
                continue

            elif move == "N":
                print("Thanks for playing! Goodbye.")
                break

        except ValueError:
            print("please enter a number between 1 and 9.")
            continue

        board[move] = "X"

        if check_win(board, "X"):
            print_board(board)
            print("Congratulations! You win!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        print("Computer is thinking...")
        ai_move(board)
        
        if check_win(board, "O"):
            print_board(board)
            print("Computer wins! Better luck next time.")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

play_game()