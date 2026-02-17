from tkinter import *
from tkinter import messagebox
import random

def choose_mode():
    global game_mode
    
    response = messagebox.askquestion("Choose Game Mode", "Do you want to play against the computer? Yes for Player vs Computer, No for Player vs Player.")
    if response == "yes":
        game_mode = "PVC"
    else:
        game_mode = "PVP"

def next_turn(row, column):
    global player

    if game_mode == "PVC" and player == players[1]:
        return
    
    if buttons[row][column]['text'] == "" and  check_winner() is False:
        if player == players[0]:
            buttons[row][column]['text'] = player

            if check_winner() is False:
                player = players[1]
                label.config(text=(players[1] + "'s turn"))

                if player == players[1] and game_mode == "PVC":
                    label.config(text="Thinking...")
                    window.after(1000, computer_move)


            elif check_winner() is True:
                label.config(text=(players[0] + " wins!"))
            elif check_winner() == "Draw":
                label.config(text="It's a draw!")
            
        else:
            buttons[row][column]['text'] = player

            if check_winner() is False:
                player = players[0]
                label.config(text=(players[0] + "'s turn"))
            elif check_winner() is True:
                label.config(text=(players[1] + " wins!"))
            elif check_winner() == "Draw":
                label.config(text="It's a draw!")

def check_winner():
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            buttons[row][0].config(bg="light green")
            buttons[row][1].config(bg="light green")
            buttons[row][2].config(bg="light green")
            return True
    for column in range(3):
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            buttons[0][column].config(bg="light green")
            buttons[1][column].config(bg="light green")
            buttons[2][column].config(bg="light green")
            return True
    
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        buttons[0][0].config(bg="light green")
        buttons[1][1].config(bg="light green")
        buttons[2][2].config(bg="light green")
        return True
    
    elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        buttons[0][2].config(bg="light green")
        buttons[1][1].config(bg="light green")
        buttons[2][0].config(bg="light green")
        return True

    elif empty_spaces() is False:
        buttons[0][0].config(bg="light yellow")
        buttons[0][1].config(bg="light yellow")
        buttons[0][2].config(bg="light yellow")
        buttons[1][0].config(bg="light yellow")
        buttons[1][1].config(bg="light yellow")
        buttons[1][2].config(bg="light yellow")
        buttons[2][0].config(bg="light yellow")
        buttons[2][1].config(bg="light yellow")
        buttons[2][2].config(bg="light yellow")
        return "Draw"
    
    else:
        return False

    
def empty_spaces():
    spaces = 9

    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] != "":
                spaces -= 1
    
    if spaces == 0:
        return False
    else:
        return True
                
def new_game():
    global player

    choose_mode()

    if game_mode == "PVC":
        player = players[0]  # human always starts
    else:
        player = random.choice(players)

    label.config(text=player + "'s turn")

    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="", bg="#F0F0F0")

def computer_move():
    global player

    if check_winner() is not False:
        return

    empty = []

    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] == "":
                empty.append((row, column))

    if empty:
        row, column = random.choice(empty)
        buttons[row][column]['text'] = players[1]

        result = check_winner()

        if result is False:
            player = players[0]
            label.config(text=players[0] + "'s turn")

        elif result is True:
            label.config(text="Computer wins!")

        elif result == "Draw":
            label.config(text="It's a draw!")

window = Tk()
window.title("Tic Tac Toe")
window.config(background="#6495ED")
window.geometry("500x780")
window.resizable(False, False)

players = ["X", "O"]
player = players[0]
game_mode = "PVP"

buttons = [[0,0,0], 
           [0,0,0], 
           [0,0,0]]

label = Label(text=player + "'s turn", font=('consolas', 40), bg="#6495ED", fg="white")
label.pack(side="top", pady=20)

resetbtn = Button(text="Restart", font=('consolas', 20), command=new_game)
resetbtn.pack(side="top", pady=10)

frame = Frame(window)
frame.pack(pady=40)

for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(frame, text="", font=('consolas', 40), width=5, height=2,
                                        command=lambda r=row, c=column: next_turn(r, c))
        buttons[row][column].grid(row=row, column=column)

choose_mode()
window.mainloop()
